using System;
using System.Collections.Generic;
using System.Drawing;
using System.Globalization;
using System.IO;
using System.Linq;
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
    /// Task 1: I(V) measurement with the NI myDAQ.
    ///   AO0  -> drives the series circuit (sample + Rs)
    ///   AI0  -> measures the real output voltage (V_drive)
    ///   AI1  -> measures the voltage drop on the series resistor Rs
    ///   V_bias = AI0 - AI1,  I = AI1 / Rs
    /// Also contains a basic Siglent SPD power supply panel (needed for Task 3, R(T)).
    /// </summary>
    public partial class Form1 : Form
    {
        // ---------- myDAQ ----------
        private DaqTask aoTask;
        private DaqTask aiTask;
        private AnalogSingleChannelWriter aoWriter;
        private AnalogMultiChannelReader aiReader;

        // ---------- sweep state ----------
        private readonly System.Windows.Forms.Timer sweepTimer = new System.Windows.Forms.Timer();
        private List<double> setpoints = new List<double>();
        private int pointIndex;
        private DateTime sweepStart;
        private StreamWriter dataFile;
        private double rs;
        private int samplesPerPoint;
        private int currentLimitWarnings;
        private readonly List<double> fitV = new List<double>();
        private readonly List<double> fitI = new List<double>();

        private static readonly CultureInfo Inv = CultureInfo.InvariantCulture;

        // myDAQ AO can source max ~2 mA. If AI0 deviates from the set value by more
        // than this, the output is most likely current limited.
        private const double OutputDeviationTolerance = 0.05; // V

        public Form1()
        {
            InitializeComponent();
            sweepTimer.Tick += SweepTimer_Tick;
            cmbAiRange.SelectedIndex = 0;
            txtFile.Text = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments),
                "IV_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt");
            SetRunningState(false);
            Log("Ready. Device name in NI MAX: " + txtDevice.Text);
        }

        // =====================================================================
        //  myDAQ helpers
        // =====================================================================

        private string Dev => txtDevice.Text.Trim();

        private double AiRange => cmbAiRange.SelectedIndex == 1 ? 2.0 : 10.0;

        private void CreateDaqTasks()
        {
            DisposeDaqTasks();

            aoTask = new DaqTask("AO_drive");
            aoTask.AOChannels.CreateVoltageChannel(Dev + "/ao0", "", -10.0, 10.0, AOVoltageUnits.Volts);
            aoTask.Control(TaskAction.Verify);
            aoWriter = new AnalogSingleChannelWriter(aoTask.Stream);

            aiTask = new DaqTask("AI_measure");
            aiTask.AIChannels.CreateVoltageChannel(Dev + "/ai0", "", AITerminalConfiguration.Differential,
                -AiRange, AiRange, AIVoltageUnits.Volts);
            aiTask.AIChannels.CreateVoltageChannel(Dev + "/ai1", "", AITerminalConfiguration.Differential,
                -AiRange, AiRange, AIVoltageUnits.Volts);
            // finite burst of N samples per point, averaged -> less noise
            aiTask.Timing.ConfigureSampleClock("", 10000.0, SampleClockActiveEdge.Rising,
                SampleQuantityMode.FiniteSamples, samplesPerPoint);
            aiTask.Control(TaskAction.Verify);
            aiReader = new AnalogMultiChannelReader(aiTask.Stream);
        }

        private void DisposeDaqTasks()
        {
            if (aoTask != null) { try { aoTask.Dispose(); } catch { } aoTask = null; }
            if (aiTask != null) { try { aiTask.Dispose(); } catch { } aiTask = null; }
            aoWriter = null;
            aiReader = null;
        }

        private void WriteAo(double volts)
        {
            aoWriter.WriteSingleSample(true, volts);
        }

        /// <summary>Returns averaged {AI0, AI1}.</summary>
        private double[] ReadAiAveraged()
        {
            aiTask.Start();
            double[,] data = aiReader.ReadMultiSample(samplesPerPoint);
            aiTask.Stop();

            int n = data.GetLength(1);
            double s0 = 0, s1 = 0;
            for (int i = 0; i < n; i++) { s0 += data[0, i]; s1 += data[1, i]; }
            return new[] { s0 / n, s1 / n };
        }

        /// <summary>Puts 0 V on AO0 with a one-off task (used on stop / errors / close).</summary>
        private void ForceAoZero()
        {
            try
            {
                if (aoWriter != null) { aoWriter.WriteSingleSample(true, 0.0); return; }
                using (var t = new DaqTask())
                {
                    t.AOChannels.CreateVoltageChannel(Dev + "/ao0", "", -10.0, 10.0, AOVoltageUnits.Volts);
                    new AnalogSingleChannelWriter(t.Stream).WriteSingleSample(true, 0.0);
                }
            }
            catch (Exception ex) { Log("WARNING: could not set AO0 to 0 V: " + ex.Message); }
        }

        private void btnTestDaq_Click(object sender, EventArgs e)
        {
            try
            {
                Device d = DaqSystem.Local.LoadDevice(Dev);
                lblDaqStatus.Text = "OK: " + d.ProductType + "  S/N " + d.SerialNumber.ToString("X");
                lblDaqStatus.ForeColor = Color.DarkGreen;
                Log("myDAQ found: " + Dev + " (" + d.ProductType + ")");

                // quick read of AI0 / AI1 with AO untouched
                samplesPerPoint = Math.Max(2, (int)numSamples.Value);
                using (var t = new DaqTask())
                {
                    t.AIChannels.CreateVoltageChannel(Dev + "/ai0", "", AITerminalConfiguration.Differential, -10, 10, AIVoltageUnits.Volts);
                    t.AIChannels.CreateVoltageChannel(Dev + "/ai1", "", AITerminalConfiguration.Differential, -10, 10, AIVoltageUnits.Volts);
                    double[] v = new AnalogMultiChannelReader(t.Stream).ReadSingleSample();
                    Log(string.Format(Inv, "  AI0 = {0:F4} V, AI1 = {1:F4} V", v[0], v[1]));
                }
            }
            catch (DaqException ex)
            {
                lblDaqStatus.Text = "Not found: " + Dev;
                lblDaqStatus.ForeColor = Color.Firebrick;
                Log("ERROR (DAQmx): " + ex.Message);
                string[] devs = DaqSystem.Local.Devices;
                Log("  Devices seen by DAQmx: " + (devs.Length == 0 ? "(none)" : string.Join(", ", devs)));
            }
        }

        // =====================================================================
        //  Sweep
        // =====================================================================

        /// <summary>
        /// Back-and-forth sweep. Starts at 0 V (or at the nearest limit if 0 is outside
        /// [Vmin, Vmax]), goes to Vmax, then Vmin, then back to the start. Repeated N cycles.
        /// </summary>
        private static List<double> BuildSweep(double vmin, double vmax, double step, int cycles)
        {
            double start = Math.Min(Math.Max(0.0, vmin), vmax);
            var pts = new List<double>();
            for (int c = 0; c < cycles; c++)
            {
                if (c == 0) pts.Add(start);
                Ramp(pts, start, vmax, step);
                Ramp(pts, vmax, vmin, step);
                Ramp(pts, vmin, start, step);
            }
            return pts;
        }

        // appends points from a (exclusive) to b (inclusive)
        private static void Ramp(List<double> pts, double a, double b, double step)
        {
            if (a == b) return;
            int n = (int)Math.Ceiling(Math.Abs(b - a) / step - 1e-9);
            for (int i = 1; i <= n; i++)
                pts.Add(Math.Round(a + (b - a) * i / n, 6));
        }

        private void btnStart_Click(object sender, EventArgs e)
        {
            double vmin = (double)numVmin.Value, vmax = (double)numVmax.Value, step = (double)numStep.Value;
            if (vmin >= vmax) { Log("ERROR: V min must be smaller than V max."); return; }
            if (Math.Max(Math.Abs(vmin), Math.Abs(vmax)) > 4.0 &&
                MessageBox.Show("The sweep goes above 4 V.\nThe lab manual allows max 4 V on a VO2 sample.\n\nContinue anyway (e.g. SMD resistor test)?",
                    "Voltage warning", MessageBoxButtons.YesNo, MessageBoxIcon.Warning) != DialogResult.Yes)
                return;

            rs = (double)numRs.Value;
            samplesPerPoint = Math.Max(2, (int)numSamples.Value);
            setpoints = BuildSweep(vmin, vmax, step, (int)numCycles.Value);
            pointIndex = 0;
            currentLimitWarnings = 0;
            fitV.Clear(); fitI.Clear();

            try
            {
                CreateDaqTasks();
            }
            catch (DaqException ex)
            {
                Log("ERROR (DAQmx): " + ex.Message);
                DisposeDaqTasks();
                return;
            }

            try
            {
                string dir = Path.GetDirectoryName(txtFile.Text);
                if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
                dataFile = new StreamWriter(txtFile.Text, false);
                dataFile.WriteLine("# I(V) measurement, myDAQ device: " + Dev + ", started " + DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss"));
                dataFile.WriteLine(string.Format(Inv,
                    "# Vmin={0} V; Vmax={1} V; step={2} V; interval={3} ms; Rs={4} Ohm; cycles={5}; samples/point={6}; AI range=+-{7} V",
                    vmin, vmax, step, numInterval.Value, rs, numCycles.Value, samplesPerPoint, AiRange));
                dataFile.WriteLine("t_s\tV_set_V\tV_drive_AI0_V\tV_Rs_AI1_V\tV_bias_V\tI_A");
            }
            catch (Exception ex)
            {
                Log("ERROR: cannot open file: " + ex.Message);
                DisposeDaqTasks();
                return;
            }

            ClearPlot();
            Log(string.Format(Inv, "Sweep started: {0} points, {1:F1} s estimated. File: {2}",
                setpoints.Count, setpoints.Count * (double)numInterval.Value / 1000.0, txtFile.Text));

            sweepStart = DateTime.Now;
            sweepTimer.Interval = (int)numInterval.Value;
            SetRunningState(true);
            sweepTimer.Start();
        }

        private void SweepTimer_Tick(object sender, EventArgs e)
        {
            if (pointIndex >= setpoints.Count) { StopSweep("Sweep finished."); return; }

            double vset = setpoints[pointIndex++];
            try
            {
                WriteAo(vset);
                double[] ai = ReadAiAveraged();
                double t = (DateTime.Now - sweepStart).TotalSeconds;
                double vDrive = ai[0];
                double vRs = ai[1];
                double vBias = vDrive - vRs;
                double current = vRs / rs;

                // raw + evaluated data to file at every tick
                dataFile.WriteLine(string.Format(Inv, "{0:F4}\t{1:F5}\t{2:F6}\t{3:F6}\t{4:F6}\t{5:E6}",
                    t, vset, vDrive, vRs, vBias, current));
                dataFile.Flush();

                // plots
                chart.Series["IV"].Points.AddXY(vBias, current * 1000.0);
                chart.Series["Vset"].Points.AddXY(t, vset);
                chart.Series["AI0"].Points.AddXY(t, vDrive);
                chart.Series["AI1"].Points.AddXY(t, vRs);

                fitV.Add(vBias); fitI.Add(current);

                bool limited = Math.Abs(vDrive - vset) > OutputDeviationTolerance + 0.01 * Math.Abs(vset);
                if (limited)
                {
                    currentLimitWarnings++;
                    if (currentLimitWarnings == 1)
                        Log(string.Format(Inv, "WARNING: AI0 = {0:F3} V differs from set {1:F3} V -> myDAQ 2 mA output limit reached?", vDrive, vset));
                }

                lblLive.ForeColor = limited ? Color.Firebrick : SystemColors.ControlText;
                lblLive.Text = string.Format(Inv,
                    "Point {0}/{1}   t = {2:F1} s   V_set = {3:F3} V   AI0 = {4:F4} V   AI1 = {5:F4} V   V_bias = {6:F4} V   I = {7:F4} mA",
                    pointIndex, setpoints.Count, t, vset, vDrive, vRs, vBias, current * 1000.0);
            }
            catch (Exception ex)
            {
                StopSweep("ERROR during measurement: " + ex.Message);
            }
        }

        private void btnStop_Click(object sender, EventArgs e)
        {
            StopSweep("Sweep stopped by user.");
        }

        private void StopSweep(string message)
        {
            sweepTimer.Stop();
            ForceAoZero();
            DisposeDaqTasks();
            if (dataFile != null) { try { dataFile.Close(); } catch { } dataFile = null; }
            SetRunningState(false);
            Log(message + " AO0 set to 0 V.");
            if (currentLimitWarnings > 0)
                Log("  " + currentLimitWarnings + " point(s) were possibly current limited (AI0 != V_set).");
            ReportFit();
        }

        /// <summary>Linear fit I = G*V_bias + I0 over all measured points -> R = 1/G.</summary>
        private void ReportFit()
        {
            int n = fitV.Count;
            if (n < 3) { lblFit.Text = "R from slope: -"; return; }
            double mx = fitV.Average(), my = fitI.Average();
            double sxx = 0, sxy = 0;
            for (int i = 0; i < n; i++) { sxx += (fitV[i] - mx) * (fitV[i] - mx); sxy += (fitV[i] - mx) * (fitI[i] - my); }
            if (sxx <= 0) { lblFit.Text = "R from slope: -"; return; }
            double g = sxy / sxx;
            string r = g == 0 ? "inf" : FormatOhm(1.0 / g);
            lblFit.Text = "R from slope: " + r;
            Log(string.Format(Inv, "Linear fit of I(V_bias): slope = {0:E4} S  ->  R = {1}  ({2} points)", g, r, n));
        }

        private static string FormatOhm(double r)
        {
            double a = Math.Abs(r);
            if (a >= 1e6) return (r / 1e6).ToString("F3", Inv) + " MOhm";
            if (a >= 1e3) return (r / 1e3).ToString("F3", Inv) + " kOhm";
            return r.ToString("F2", Inv) + " Ohm";
        }

        private void SetRunningState(bool running)
        {
            btnStart.Enabled = !running;
            btnStop.Enabled = running;
            grpDaq.Enabled = !running;
            grpSweep.Enabled = !running;
            grpFile.Enabled = !running;
            btnRT.Enabled = !running;
        }

        private void ClearPlot()
        {
            foreach (Series s in chart.Series) s.Points.Clear();
            lblFit.Text = "R from slope: -";
        }

        private void btnClear_Click(object sender, EventArgs e) => ClearPlot();

        // Task 3: opens the R(T) window (modal, so I(V) and R(T) never use the myDAQ at the same time)
        private void btnRT_Click(object sender, EventArgs e)
        {
            using (var f = new RTForm(Dev, (double)numRs.Value, PsuResource))
                f.ShowDialog(this);
        }

        private void btnBrowse_Click(object sender, EventArgs e)
        {
            using (var dlg = new SaveFileDialog())
            {
                dlg.Filter = "Text files (*.txt)|*.txt|All files (*.*)|*.*";
                dlg.FileName = Path.GetFileName(txtFile.Text);
                try { dlg.InitialDirectory = Path.GetDirectoryName(txtFile.Text); } catch { }
                if (dlg.ShowDialog(this) == DialogResult.OK) txtFile.Text = dlg.FileName;
            }
        }

        private void btnNewName_Click(object sender, EventArgs e)
        {
            string dir = "";
            try { dir = Path.GetDirectoryName(txtFile.Text); } catch { }
            if (string.IsNullOrEmpty(dir)) dir = Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments);
            txtFile.Text = Path.Combine(dir, "IV_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt");
        }

        // =====================================================================
        //  Siglent SPD power supply (VISA + SCPI) – prepared for Task 3
        // =====================================================================

        private string PsuResource => cmbPsu.Text.Trim();

        /// <summary>Sends SCPI commands; if the last one ends with '?', returns its answer.</summary>
        private string PsuSend(params string[] commands)
        {
            if (PsuResource == "") throw new InvalidOperationException("No power supply VISA resource selected.");
            using (var rm = new ResourceManager())
            using (var session = rm.Open(PsuResource) as MessageBasedSession)
            {
                if (session == null) throw new InvalidOperationException("Failed to open session.");
                session.TimeoutMilliseconds = 2000;
                string answer = null;
                foreach (string cmd in commands)
                {
                    session.RawIO.Write(cmd + "\n");
                    if (cmd.TrimEnd().EndsWith("?"))
                        answer = session.RawIO.ReadString().Trim();
                    Thread.Sleep(50); // Siglent SPD needs a short pause between commands
                }
                return answer;
            }
        }

        private void btnPsuScan_Click(object sender, EventArgs e)
        {
            try
            {
                using (var rm = new ResourceManager())
                {
                    string[] found = rm.Find("USB?*INSTR").ToArray();
                    cmbPsu.Items.Clear();
                    cmbPsu.Items.AddRange(found);
                    // Siglent USB vendor ID is 0xF4EC
                    string sig = found.FirstOrDefault(s => s.ToUpperInvariant().Contains("0XF4EC"));
                    if (sig != null) cmbPsu.Text = sig;
                    else if (found.Length > 0) cmbPsu.SelectedIndex = 0;
                    Log("VISA USB instruments: " + (found.Length == 0 ? "(none)" : string.Join(", ", found)));
                }
            }
            catch (Exception ex) { Log("VISA scan: " + ex.Message); }
        }

        private void btnPsuIdn_Click(object sender, EventArgs e)
        {
            try
            {
                string idn = PsuSend("*IDN?");
                lblPsuIdn.Text = idn;
                Log("Power supply: " + idn);
            }
            catch (Exception ex) { lblPsuIdn.Text = "error"; Log("ERROR (power supply): " + ex.Message); }
        }

        private void btnPsuApply_Click(object sender, EventArgs e)
        {
            try
            {
                string v = ((double)numPsuV.Value).ToString("F3", Inv);
                string i = ((double)numPsuI.Value).ToString("F3", Inv);
                PsuSend("CH1:VOLTage " + v, "CH1:CURRent " + i);
                Log("Power supply CH1 set: " + v + " V, current limit " + i + " A");
            }
            catch (Exception ex) { Log("ERROR (power supply): " + ex.Message); }
        }

        private void btnPsuOn_Click(object sender, EventArgs e)
        {
            try { PsuSend("OUTPut CH1,ON"); Log("Power supply output ON."); }
            catch (Exception ex) { Log("ERROR (power supply): " + ex.Message); }
        }

        private void btnPsuOff_Click(object sender, EventArgs e)
        {
            try { PsuSend("OUTPut CH1,OFF"); Log("Power supply output OFF."); }
            catch (Exception ex) { Log("ERROR (power supply): " + ex.Message); }
        }

        // =====================================================================
        //  misc
        // =====================================================================

        private void Log(string msg)
        {
            txtLog.AppendText("[" + DateTime.Now.ToString("HH:mm:ss") + "] " + msg + Environment.NewLine);
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (sweepTimer.Enabled) StopSweep("Window closed during sweep.");
            base.OnFormClosing(e);
        }
    }
}
