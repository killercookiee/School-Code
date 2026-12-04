using System;
using System.Drawing;
using System.Globalization;
using System.IO;
using System.Threading;
using System.Windows.Forms;
using System.Windows.Forms.DataVisualization.Charting;
using Ivi.Visa;
using NationalInstruments.DAQmx;
using NationalInstruments.Visa;
using DaqTask = NationalInstruments.DAQmx.Task;

namespace neuromorph_control
{
    /// <summary>
    /// Task 3: R(T) measurement.
    ///  - constant drive voltage on the sample (myDAQ AO0), same circuit as I(V)
    ///  - AI0 / AI1 -> V_bias, I, R_sample = V_bias / I
    ///  - PT-1000 read by the myDAQ DMM (2-wire, 2 kOhm range): T = (R - 1000) / 3.851
    ///  - Siglent SPD CH1 drives the Peltier, voltage swept slowly up and back down
    /// </summary>
    public partial class RTForm : Form
    {
        private static readonly CultureInfo Inv = CultureInfo.InvariantCulture;
        // V/s. The lab manual says 0.1 V / 15 s; the supervisor approved 0.2 V / 15 s on 12 Nov 2026.
        private const double MaxRampRate = 0.2 / 15.0;
        private const double Pt1000R0 = 1000.0, Pt1000Alpha = 3.851;

        private readonly string dev;
        private readonly string psuResource;

        private DaqTask aoTask, aiTask, dmmTask;
        private AnalogSingleChannelWriter aoWriter;
        private AnalogMultiChannelReader aiReader;
        private AnalogSingleChannelReader dmmReader;
        private ResourceManager visaRm;
        private MessageBasedSession psu;
        private StreamWriter dataFile;

        private readonly System.Windows.Forms.Timer timer = new System.Windows.Forms.Timer();
        private DateTime startTime, lastStepTime;
        private double peltierSet, pStart, pMax, pStep, pInterval, tMax, rs, vDrive;
        private int direction; // +1 heating ramp, -1 cooling ramp
        private int samples;

        // fixed-voltage mode: Peltier at a constant voltage for heatTime, then OFF and record cooling for coolTime
        private bool fixedMode;
        private double holdV, heatTime, coolTime;
        private DateTime coolStart;

        public RTForm(string device, double seriesResistance, string psuVisaResource)
        {
            InitializeComponent();
            dev = device;
            psuResource = psuVisaResource;
            numRs.Value = (decimal)Math.Min(Math.Max(seriesResistance, 1), 10000000);
            timer.Tick += Timer_Tick;
            txtFile.Text = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments),
                "RT_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt");
            SetupChart();
            SetRunning(false);
            Log("myDAQ: " + dev + "   Power supply: " + psuResource);
            Log("Check: Peltier red cable -> PSU +, black -> PSU -.  PT-1000 (blue) -> myDAQ DMM (V/Ohm and COM).");
        }

        // =====================================================================
        //  chart
        // =====================================================================
        private void SetupChart()
        {
            chart.ChartAreas.Clear(); chart.Series.Clear(); chart.Legends.Clear();
            var legend = new Legend("L") { Docking = Docking.Top };
            chart.Legends.Add(legend);

            var rt = new ChartArea("RT");
            rt.AxisX.Title = "T (°C)";
            rt.AxisY.Title = "R_sample (Ohm)";
            rt.AxisY.IsLogarithmic = true;
            rt.AxisX.IsStartedFromZero = false;
            rt.AxisX.LabelStyle.Format = "0.#";
            rt.AxisX.MajorGrid.LineColor = rt.AxisY.MajorGrid.LineColor = Color.Gainsboro;
            chart.ChartAreas.Add(rt);

            var tt = new ChartArea("Time");
            tt.AxisX.Title = "t (s)";
            tt.AxisY.Title = "T (°C)";
            tt.AxisY2.Title = "V_Peltier (V)";
            tt.AxisY2.Enabled = AxisEnabled.True;
            tt.AxisY.IsStartedFromZero = false;
            tt.AxisX.LabelStyle.Format = "0";
            tt.AxisX.MajorGrid.LineColor = tt.AxisY.MajorGrid.LineColor = Color.Gainsboro;
            tt.AxisY2.MajorGrid.Enabled = false;
            chart.ChartAreas.Add(tt);

            AddSeries("Heat", "RT", "R(T) heating", Color.Firebrick, true);
            AddSeries("Cool", "RT", "R(T) cooling", Color.RoyalBlue, true);
            AddSeries("T", "Time", "T (PT-1000)", Color.DarkOrange, false);
            var vp = AddSeries("Vp", "Time", "V_Peltier (meas.)", Color.Gray, false);
            vp.YAxisType = AxisType.Secondary;
        }

        private Series AddSeries(string name, string area, string legend, Color c, bool markers)
        {
            var s = new Series(name)
            {
                ChartArea = area, ChartType = SeriesChartType.Line, Color = c,
                LegendText = legend, Legend = "L", BorderWidth = 2
            };
            if (markers) { s.MarkerStyle = MarkerStyle.Circle; s.MarkerSize = 4; }
            chart.Series.Add(s);
            return s;
        }

        // =====================================================================
        //  instruments
        // =====================================================================
        private void OpenInstruments()
        {
            aoTask = new DaqTask("RT_AO");
            aoTask.AOChannels.CreateVoltageChannel(dev + "/ao0", "", -10, 10, AOVoltageUnits.Volts);
            aoWriter = new AnalogSingleChannelWriter(aoTask.Stream);

            aiTask = new DaqTask("RT_AI");
            aiTask.AIChannels.CreateVoltageChannel(dev + "/ai0", "", AITerminalConfiguration.Differential, -10, 10, AIVoltageUnits.Volts);
            aiTask.AIChannels.CreateVoltageChannel(dev + "/ai1", "", AITerminalConfiguration.Differential, -10, 10, AIVoltageUnits.Volts);
            aiTask.Timing.ConfigureSampleClock("", 10000.0, SampleClockActiveEdge.Rising, SampleQuantityMode.FiniteSamples, samples);
            aiTask.Control(TaskAction.Verify);
            aiReader = new AnalogMultiChannelReader(aiTask.Stream);

            // myDAQ DMM: 2-wire resistance, 2 kOhm range, 1 mA internal excitation (tested)
            dmmTask = new DaqTask("RT_DMM");
            dmmTask.AIChannels.CreateResistanceChannel(dev + "/dmm", "", 0, 2000,
                AIResistanceConfiguration.TwoWire, AIExcitationSource.Internal, 0.001, AIResistanceUnits.Ohms);
            dmmTask.Control(TaskAction.Verify);
            dmmReader = new AnalogSingleChannelReader(dmmTask.Stream);

            visaRm = new ResourceManager();
            psu = (MessageBasedSession)visaRm.Open(psuResource);
            psu.TimeoutMilliseconds = 2000;
        }

        private void CloseInstruments()
        {
            foreach (var t in new[] { aoTask, aiTask, dmmTask }) { try { t?.Dispose(); } catch { } }
            aoTask = aiTask = dmmTask = null; aoWriter = null; aiReader = null; dmmReader = null;
            try { psu?.Dispose(); } catch { }
            try { visaRm?.Dispose(); } catch { }
            psu = null; visaRm = null;
        }

        private void PsuWrite(string cmd)
        {
            psu.RawIO.Write(cmd + "\n");
            Thread.Sleep(50); // Siglent needs a short pause between commands
        }

        private double PsuQuery(string cmd)
        {
            psu.RawIO.Write(cmd + "\n");
            Thread.Sleep(30);
            string a = psu.RawIO.ReadString().Trim();
            double v;
            return double.TryParse(a, NumberStyles.Float, Inv, out v) ? v : double.NaN;
        }

        private void PsuSetVoltage(double v) => PsuWrite("CH1:VOLTage " + v.ToString("F3", Inv));

        /// <summary>One-off command with its own session (manual ON/OFF when no sweep runs).</summary>
        private void PsuOneShot(string cmd)
        {
            using (var rm = new ResourceManager())
            using (var s = (MessageBasedSession)rm.Open(psuResource))
            {
                s.TimeoutMilliseconds = 2000;
                s.RawIO.Write(cmd + "\n");
                Thread.Sleep(50);
            }
        }

        private double[] ReadAi()
        {
            aiTask.Start();
            double[,] d = aiReader.ReadMultiSample(samples);
            aiTask.Stop();
            double s0 = 0, s1 = 0; int n = d.GetLength(1);
            for (int i = 0; i < n; i++) { s0 += d[0, i]; s1 += d[1, i]; }
            return new[] { s0 / n, s1 / n };
        }

        // =====================================================================
        //  sweep
        // =====================================================================
        private void btnStart_Click(object sender, EventArgs e)
        {
            pStart = (double)numPStart.Value; pMax = (double)numPMax.Value;
            pStep = (double)numPStep.Value; pInterval = (double)numPInterval.Value;
            tMax = (double)numTmax.Value; rs = (double)numRs.Value; vDrive = (double)numDrive.Value;
            samples = Math.Max(2, (int)numSamples.Value);

            fixedMode = chkFixed.Checked;
            holdV = (double)numHoldV.Value; heatTime = (double)numHeatT.Value; coolTime = (double)numCoolT.Value;

            if (fixedMode)
            {
                if (holdV <= 0) { Log("ERROR: fixed Peltier voltage must be > 0 V."); return; }
                Log("NOTE: fixed-voltage mode heats faster than the approved 0.2 V / 15 s ramp. The PT-1000 lags the chip, so the transition reads too high on heating and too low on cooling (the hysteresis looks wider).");
            }
            else
            {
                if (pMax <= pStart) { Log("ERROR: Peltier V max must be larger than V start."); return; }
                double rate = pStep / pInterval;
                if (rate > MaxRampRate * 1.0001)
                {
                    Log(string.Format(Inv, "ERROR: ramp {0:F4} V/s is faster than the allowed 0.2 V / 15 s = {1:F4} V/s (supervisor-approved limit). Use a smaller step or a longer interval.", rate, MaxRampRate));
                    return;
                }
            }

            try
            {
                OpenInstruments();
                dataFile = new StreamWriter(txtFile.Text, false);
                dataFile.WriteLine("# R(T) measurement, myDAQ " + dev + ", PSU " + psuResource + ", started " + DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss"));
                if (fixedMode)
                    dataFile.WriteLine(string.Format(Inv,
                        "# FIXED-VOLTAGE MODE: V_drive={0} V; Rs={1} Ohm; Peltier {2} V for max {3} s (or until T_max={4} C), then OFF and cooling recorded for {5} s; I_limit={6} A; meas interval={7} ms; samples={8}; PT1000: R=1000+3.851*T",
                        vDrive, rs, holdV, heatTime, tMax, coolTime, numPCurr.Value, numMeasInt.Value, samples));
                else
                    dataFile.WriteLine(string.Format(Inv,
                        "# V_drive={0} V; Rs={1} Ohm; Peltier {2}->{3}->{2} V, step {4} V every {5} s; I_limit={6} A; T_max={7} C; meas interval={8} ms; samples={9}; PT1000: R=1000+3.851*T",
                        vDrive, rs, pStart, pMax, pStep, pInterval, numPCurr.Value, tMax, numMeasInt.Value, samples));
                dataFile.WriteLine("t_s\tV_peltier_set_V\tV_peltier_meas_V\tI_peltier_meas_A\tR_PT1000_Ohm\tT_C\tV_drive_AI0_V\tV_Rs_AI1_V\tV_bias_V\tI_A\tR_sample_Ohm\tphase");

                aoWriter.WriteSingleSample(true, vDrive);
                peltierSet = fixedMode ? holdV : pStart;
                direction = +1;
                PsuWrite("CH1:CURRent " + ((double)numPCurr.Value).ToString("F3", Inv));
                PsuSetVoltage(peltierSet);
                PsuWrite("OUTPut CH1,ON");
            }
            catch (Exception ex)
            {
                Log("ERROR at start: " + ex.Message);
                SafeShutdown();
                return;
            }

            foreach (Series s in chart.Series) s.Points.Clear();
            startTime = lastStepTime = DateTime.Now;
            if (fixedMode)
                Log(string.Format(Inv, "R(T) fixed-voltage run started. Sample drive {0} V. Peltier {1} V for max {2} s (or until {3} °C), then OFF + {4} s cooling. Output ON.",
                    vDrive, holdV, heatTime, tMax, coolTime));
            else
            {
                double total = 2 * (pMax - pStart) / pStep * pInterval;
                Log(string.Format(Inv, "R(T) sweep started. Sample drive {0} V. Peltier {1} -> {2} -> {1} V, about {3:F0} min. Output ON.",
                    vDrive, pStart, pMax, total / 60));
            }
            timer.Interval = (int)numMeasInt.Value;
            SetRunning(true);
            timer.Start();
        }

        private void Timer_Tick(object sender, EventArgs e)
        {
            try
            {
                DateTime now = DateTime.Now;
                double t = (now - startTime).TotalSeconds;

                double[] ai = ReadAi();
                double rPt = dmmReader.ReadSingleSample();
                double temp = (rPt - Pt1000R0) / Pt1000Alpha;
                double vpMeas = PsuQuery("MEASure:VOLTage? CH1");
                double ipMeas = PsuQuery("MEASure:CURRent? CH1");

                double vBias = ai[0] - ai[1];
                double current = ai[1] / rs;
                double rSample = Math.Abs(current) > 1e-9 ? vBias / current : double.NaN;
                string phase = direction > 0 ? "heat" : "cool";

                dataFile.WriteLine(string.Format(Inv, "{0:F2}\t{1:F3}\t{2:F3}\t{3:F3}\t{4:F2}\t{5:F2}\t{6:F6}\t{7:F6}\t{8:F6}\t{9:E6}\t{10:E6}\t{11}",
                    t, peltierSet, vpMeas, ipMeas, rPt, temp, ai[0], ai[1], vBias, current, rSample, phase));
                dataFile.Flush();

                if (rSample > 0) chart.Series[direction > 0 ? "Heat" : "Cool"].Points.AddXY(temp, rSample);
                chart.Series["T"].Points.AddXY(t, temp);
                if (!double.IsNaN(vpMeas)) chart.Series["Vp"].Points.AddXY(t, vpMeas);

                lblLive.Text = string.Format(Inv,
                    "t = {0:F0} s   Peltier set {1:F2} V / meas {2:F2} V, {3:F2} A   PT1000 {4:F1} Ohm -> T = {5:F1} °C   V_bias = {6:F4} V   I = {7:F4} mA   R = {8}   [{9}]",
                    t, peltierSet, vpMeas, ipMeas, rPt, temp, vBias, current * 1e3, FormatOhm(rSample), phase);

                if (fixedMode)
                {
                    if (direction > 0 && (t >= heatTime || temp >= tMax))
                    {
                        direction = -1;
                        coolStart = now;
                        peltierSet = 0;
                        PsuSetVoltage(0);
                        PsuWrite("OUTPut CH1,OFF");
                        Log(string.Format(Inv, "{0} at t = {1:F0} s, T = {2:F1} °C -> Peltier OFF, recording cooling for {3} s.",
                            temp >= tMax ? "T_max reached" : "Heat time over", t, temp, coolTime));
                    }
                    else if (direction < 0 && (now - coolStart).TotalSeconds >= coolTime)
                    {
                        StopSweep("Fixed-voltage R(T) run finished.");
                    }
                    return;
                }

                // safety: temperature limit -> start cooling
                if (direction > 0 && temp >= tMax)
                {
                    direction = -1;
                    Log(string.Format(Inv, "T = {0:F1} °C reached T_max = {1} °C at {2:F2} V -> starting the cooling ramp.", temp, tMax, peltierSet));
                }

                // advance the Peltier ramp
                if ((now - lastStepTime).TotalSeconds >= pInterval)
                {
                    lastStepTime = now;
                    if (direction > 0)
                    {
                        peltierSet = Math.Min(pMax, Math.Round(peltierSet + pStep, 4));
                        if (peltierSet >= pMax) { direction = -1; Log("Peltier V max reached -> cooling ramp."); }
                    }
                    else
                    {
                        peltierSet = Math.Max(pStart, Math.Round(peltierSet - pStep, 4));
                        if (peltierSet <= pStart) { StopSweep("R(T) sweep finished."); return; }
                    }
                    PsuSetVoltage(peltierSet);
                }
            }
            catch (Exception ex)
            {
                StopSweep("ERROR during R(T) measurement: " + ex.Message);
            }
        }

        private void btnStop_Click(object sender, EventArgs e) => StopSweep("R(T) sweep stopped by user.");

        private void StopSweep(string msg)
        {
            timer.Stop();
            SafeShutdown();
            SetRunning(false);
            Log(msg + " Peltier 0 V + output OFF, AO0 = 0 V.");
        }

        /// <summary>Peltier to 0 V and OFF, sample drive to 0 V, close everything.</summary>
        private void SafeShutdown()
        {
            try { if (psu != null) { PsuSetVoltage(0); PsuWrite("OUTPut CH1,OFF"); } }
            catch (Exception ex) { Log("WARNING: could not switch the power supply off: " + ex.Message + "  -> press Output OFF / use the front panel!"); }
            try { aoWriter?.WriteSingleSample(true, 0.0); }
            catch (Exception ex) { Log("WARNING: could not set AO0 to 0 V: " + ex.Message); }
            CloseInstruments();
            if (dataFile != null) { try { dataFile.Close(); } catch { } dataFile = null; }
        }

        // =====================================================================
        //  manual power supply control (item g)
        // =====================================================================
        private void btnOutOn_Click(object sender, EventArgs e)
        {
            try
            {
                PsuOneShot("CH1:CURRent " + ((double)numPCurr.Value).ToString("F3", Inv));
                PsuOneShot("CH1:VOLTage " + ((double)numManualV.Value).ToString("F3", Inv));
                PsuOneShot("OUTPut CH1,ON");
                Log(string.Format(Inv, "Manual: Peltier {0} V (limit {1} A), output ON.", numManualV.Value, numPCurr.Value));
            }
            catch (Exception ex) { Log("ERROR (power supply): " + ex.Message); }
        }

        private void btnOutOff_Click(object sender, EventArgs e)
        {
            try
            {
                if (psu != null) { PsuWrite("OUTPut CH1,OFF"); }   // during a sweep: use the open session
                else PsuOneShot("OUTPut CH1,OFF");
                Log("Power supply output OFF.");
                if (timer.Enabled) StopSweep("Output switched OFF manually -> sweep stopped.");
            }
            catch (Exception ex) { Log("ERROR (power supply): " + ex.Message); }
        }

        private void btnReadT_Click(object sender, EventArgs e)
        {
            try
            {
                using (var t = new DaqTask())
                {
                    t.AIChannels.CreateResistanceChannel(dev + "/dmm", "", 0, 2000,
                        AIResistanceConfiguration.TwoWire, AIExcitationSource.Internal, 0.001, AIResistanceUnits.Ohms);
                    double r = new AnalogSingleChannelReader(t.Stream).ReadSingleSample();
                    Log(string.Format(Inv, "PT-1000: {0:F1} Ohm -> T = {1:F1} °C", r, (r - Pt1000R0) / Pt1000Alpha));
                }
            }
            catch (Exception ex) { Log("ERROR (DMM): " + ex.Message); }
        }

        // =====================================================================
        //  misc
        // =====================================================================
        private void btnBrowse_Click(object sender, EventArgs e)
        {
            using (var dlg = new SaveFileDialog { Filter = "Text files (*.txt)|*.txt|All files (*.*)|*.*" })
            {
                dlg.FileName = Path.GetFileName(txtFile.Text);
                try { dlg.InitialDirectory = Path.GetDirectoryName(txtFile.Text); } catch { }
                if (dlg.ShowDialog(this) == DialogResult.OK) txtFile.Text = dlg.FileName;
            }
        }

        private void SetRunning(bool running)
        {
            btnStart.Enabled = !running;
            btnStop.Enabled = running;
            grpSample.Enabled = grpPeltier.Enabled = grpFile.Enabled = grpFixed.Enabled = !running;
            btnOutOn.Enabled = !running;
            btnReadT.Enabled = !running;
        }

        private static string FormatOhm(double r)
        {
            if (double.IsNaN(r)) return "-";
            double a = Math.Abs(r);
            if (a >= 1e6) return (r / 1e6).ToString("F3", Inv) + " MOhm";
            if (a >= 1e3) return (r / 1e3).ToString("F2", Inv) + " kOhm";
            return r.ToString("F1", Inv) + " Ohm";
        }

        private void Log(string m) => txtLog.AppendText("[" + DateTime.Now.ToString("HH:mm:ss") + "] " + m + Environment.NewLine);

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (timer.Enabled) StopSweep("Window closed during sweep.");
            base.OnFormClosing(e);
        }
    }
}
