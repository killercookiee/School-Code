namespace neuromorph_control
{
    partial class RTForm
    {
        private System.ComponentModel.IContainer components = null;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null)) components.Dispose();
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        private void InitializeComponent()
        {
            this.grpSample = new System.Windows.Forms.GroupBox();
            this.lblDrive = new System.Windows.Forms.Label();
            this.numDrive = new System.Windows.Forms.NumericUpDown();
            this.lblRs = new System.Windows.Forms.Label();
            this.numRs = new System.Windows.Forms.NumericUpDown();
            this.grpFixed = new System.Windows.Forms.GroupBox();
            this.chkFixed = new System.Windows.Forms.CheckBox();
            this.lblHoldV = new System.Windows.Forms.Label();
            this.numHoldV = new System.Windows.Forms.NumericUpDown();
            this.lblHeatT = new System.Windows.Forms.Label();
            this.numHeatT = new System.Windows.Forms.NumericUpDown();
            this.lblCoolT = new System.Windows.Forms.Label();
            this.numCoolT = new System.Windows.Forms.NumericUpDown();
            this.lblSamples = new System.Windows.Forms.Label();
            this.numSamples = new System.Windows.Forms.NumericUpDown();
            this.grpPeltier = new System.Windows.Forms.GroupBox();
            this.lblPStart = new System.Windows.Forms.Label();
            this.numPStart = new System.Windows.Forms.NumericUpDown();
            this.lblPMax = new System.Windows.Forms.Label();
            this.numPMax = new System.Windows.Forms.NumericUpDown();
            this.lblPStep = new System.Windows.Forms.Label();
            this.numPStep = new System.Windows.Forms.NumericUpDown();
            this.lblPInterval = new System.Windows.Forms.Label();
            this.numPInterval = new System.Windows.Forms.NumericUpDown();
            this.lblPCurr = new System.Windows.Forms.Label();
            this.numPCurr = new System.Windows.Forms.NumericUpDown();
            this.lblTmax = new System.Windows.Forms.Label();
            this.numTmax = new System.Windows.Forms.NumericUpDown();
            this.lblMeasInt = new System.Windows.Forms.Label();
            this.numMeasInt = new System.Windows.Forms.NumericUpDown();
            this.grpFile = new System.Windows.Forms.GroupBox();
            this.txtFile = new System.Windows.Forms.TextBox();
            this.btnBrowse = new System.Windows.Forms.Button();
            this.btnStart = new System.Windows.Forms.Button();
            this.btnStop = new System.Windows.Forms.Button();
            this.grpManual = new System.Windows.Forms.GroupBox();
            this.lblManualV = new System.Windows.Forms.Label();
            this.numManualV = new System.Windows.Forms.NumericUpDown();
            this.btnOutOn = new System.Windows.Forms.Button();
            this.btnOutOff = new System.Windows.Forms.Button();
            this.btnReadT = new System.Windows.Forms.Button();
            this.chart = new System.Windows.Forms.DataVisualization.Charting.Chart();
            this.lblLive = new System.Windows.Forms.Label();
            this.txtLog = new System.Windows.Forms.TextBox();
            this.grpSample.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numDrive)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numRs)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numSamples)).BeginInit();
            this.grpPeltier.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numPStart)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPMax)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPStep)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPInterval)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPCurr)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numTmax)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numMeasInt)).BeginInit();
            this.grpFixed.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numHoldV)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numHeatT)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCoolT)).BeginInit();
            this.grpFile.SuspendLayout();
            this.grpManual.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numManualV)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.chart)).BeginInit();
            this.SuspendLayout();
            //
            // grpSample
            //
            this.grpSample.Controls.Add(this.lblDrive);
            this.grpSample.Controls.Add(this.numDrive);
            this.grpSample.Controls.Add(this.lblRs);
            this.grpSample.Controls.Add(this.numRs);
            this.grpSample.Controls.Add(this.lblSamples);
            this.grpSample.Controls.Add(this.numSamples);
            this.grpSample.Location = new System.Drawing.Point(10, 10);
            this.grpSample.Name = "grpSample";
            this.grpSample.Size = new System.Drawing.Size(300, 110);
            this.grpSample.TabStop = false;
            this.grpSample.Text = "Sample (constant drive on AO0)";
            //
            // lblDrive
            //
            this.lblDrive.AutoSize = true;
            this.lblDrive.Location = new System.Drawing.Point(10, 28);
            this.lblDrive.Name = "lblDrive";
            this.lblDrive.Text = "Drive voltage (V):";
            //
            // numDrive
            //
            this.numDrive.DecimalPlaces = 3;
            this.numDrive.Increment = new decimal(new int[] { 5, 0, 0, 131072 });
            this.numDrive.Location = new System.Drawing.Point(180, 25);
            this.numDrive.Maximum = new decimal(new int[] { 2, 0, 0, 0 });
            this.numDrive.Name = "numDrive";
            this.numDrive.Size = new System.Drawing.Size(100, 20);
            this.numDrive.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numDrive.Value = new decimal(new int[] { 3, 0, 0, 65536 });
            //
            // lblRs
            //
            this.lblRs.AutoSize = true;
            this.lblRs.Location = new System.Drawing.Point(10, 56);
            this.lblRs.Name = "lblRs";
            this.lblRs.Text = "Series resistance Rs (Ohm):";
            //
            // numRs
            //
            this.numRs.DecimalPlaces = 1;
            this.numRs.Increment = new decimal(new int[] { 100, 0, 0, 0 });
            this.numRs.Location = new System.Drawing.Point(180, 53);
            this.numRs.Maximum = new decimal(new int[] { 10000000, 0, 0, 0 });
            this.numRs.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            this.numRs.Name = "numRs";
            this.numRs.Size = new System.Drawing.Size(100, 20);
            this.numRs.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numRs.Value = new decimal(new int[] { 2170, 0, 0, 0 });
            //
            // lblSamples
            //
            this.lblSamples.AutoSize = true;
            this.lblSamples.Location = new System.Drawing.Point(10, 84);
            this.lblSamples.Name = "lblSamples";
            this.lblSamples.Text = "Samples averaged / point:";
            //
            // numSamples
            //
            this.numSamples.Location = new System.Drawing.Point(180, 81);
            this.numSamples.Maximum = new decimal(new int[] { 2000, 0, 0, 0 });
            this.numSamples.Minimum = new decimal(new int[] { 2, 0, 0, 0 });
            this.numSamples.Name = "numSamples";
            this.numSamples.Size = new System.Drawing.Size(100, 20);
            this.numSamples.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numSamples.Value = new decimal(new int[] { 100, 0, 0, 0 });
            //
            // grpPeltier
            //
            this.grpPeltier.Controls.Add(this.lblPStart);
            this.grpPeltier.Controls.Add(this.numPStart);
            this.grpPeltier.Controls.Add(this.lblPMax);
            this.grpPeltier.Controls.Add(this.numPMax);
            this.grpPeltier.Controls.Add(this.lblPStep);
            this.grpPeltier.Controls.Add(this.numPStep);
            this.grpPeltier.Controls.Add(this.lblPInterval);
            this.grpPeltier.Controls.Add(this.numPInterval);
            this.grpPeltier.Controls.Add(this.lblPCurr);
            this.grpPeltier.Controls.Add(this.numPCurr);
            this.grpPeltier.Controls.Add(this.lblTmax);
            this.grpPeltier.Controls.Add(this.numTmax);
            this.grpPeltier.Controls.Add(this.lblMeasInt);
            this.grpPeltier.Controls.Add(this.numMeasInt);
            this.grpPeltier.Location = new System.Drawing.Point(10, 125);
            this.grpPeltier.Name = "grpPeltier";
            this.grpPeltier.Size = new System.Drawing.Size(300, 222);
            this.grpPeltier.TabStop = false;
            this.grpPeltier.Text = "Peltier sweep (Siglent SPD CH1)";
            //
            // lblPStart
            //
            this.lblPStart.AutoSize = true;
            this.lblPStart.Location = new System.Drawing.Point(10, 28);
            this.lblPStart.Name = "lblPStart";
            this.lblPStart.Text = "Start / end voltage (V):";
            //
            // numPStart
            //
            this.numPStart.DecimalPlaces = 2;
            this.numPStart.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPStart.Location = new System.Drawing.Point(180, 25);
            this.numPStart.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numPStart.Name = "numPStart";
            this.numPStart.Size = new System.Drawing.Size(100, 20);
            this.numPStart.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            //
            // lblPMax
            //
            this.lblPMax.AutoSize = true;
            this.lblPMax.Location = new System.Drawing.Point(10, 56);
            this.lblPMax.Name = "lblPMax";
            this.lblPMax.Text = "Max voltage (V, <= 8):";
            //
            // numPMax
            //
            this.numPMax.DecimalPlaces = 2;
            this.numPMax.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPMax.Location = new System.Drawing.Point(180, 53);
            this.numPMax.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numPMax.Name = "numPMax";
            this.numPMax.Size = new System.Drawing.Size(100, 20);
            this.numPMax.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numPMax.Value = new decimal(new int[] { 6, 0, 0, 0 });
            //
            // lblPStep
            //
            this.lblPStep.AutoSize = true;
            this.lblPStep.Location = new System.Drawing.Point(10, 84);
            this.lblPStep.Name = "lblPStep";
            this.lblPStep.Text = "Step (V):";
            //
            // numPStep
            //
            this.numPStep.DecimalPlaces = 2;
            this.numPStep.Increment = new decimal(new int[] { 1, 0, 0, 131072 });
            this.numPStep.Location = new System.Drawing.Point(180, 81);
            this.numPStep.Maximum = new decimal(new int[] { 5, 0, 0, 65536 });
            this.numPStep.Minimum = new decimal(new int[] { 1, 0, 0, 131072 });
            this.numPStep.Name = "numPStep";
            this.numPStep.Size = new System.Drawing.Size(100, 20);
            this.numPStep.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numPStep.Value = new decimal(new int[] { 1, 0, 0, 65536 });
            //
            // lblPInterval
            //
            this.lblPInterval.AutoSize = true;
            this.lblPInterval.Location = new System.Drawing.Point(10, 112);
            this.lblPInterval.Name = "lblPInterval";
            this.lblPInterval.Text = "Time per step (s, max 0.2 V/15 s):";
            //
            // numPInterval
            //
            this.numPInterval.Location = new System.Drawing.Point(180, 109);
            this.numPInterval.Maximum = new decimal(new int[] { 600, 0, 0, 0 });
            this.numPInterval.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            this.numPInterval.Name = "numPInterval";
            this.numPInterval.Size = new System.Drawing.Size(100, 20);
            this.numPInterval.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numPInterval.Value = new decimal(new int[] { 20, 0, 0, 0 });
            //
            // lblPCurr
            //
            this.lblPCurr.AutoSize = true;
            this.lblPCurr.Location = new System.Drawing.Point(10, 140);
            this.lblPCurr.Name = "lblPCurr";
            this.lblPCurr.Text = "Current limit (A):";
            //
            // numPCurr
            //
            this.numPCurr.DecimalPlaces = 2;
            this.numPCurr.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPCurr.Location = new System.Drawing.Point(180, 137);
            this.numPCurr.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numPCurr.Minimum = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPCurr.Name = "numPCurr";
            this.numPCurr.Size = new System.Drawing.Size(100, 20);
            this.numPCurr.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numPCurr.Value = new decimal(new int[] { 4, 0, 0, 0 });
            //
            // lblTmax
            //
            this.lblTmax.AutoSize = true;
            this.lblTmax.Location = new System.Drawing.Point(10, 168);
            this.lblTmax.Name = "lblTmax";
            this.lblTmax.Text = "T max -> start cooling (°C):";
            //
            // numTmax
            //
            this.numTmax.Location = new System.Drawing.Point(180, 165);
            this.numTmax.Maximum = new decimal(new int[] { 100, 0, 0, 0 });
            this.numTmax.Minimum = new decimal(new int[] { 30, 0, 0, 0 });
            this.numTmax.Name = "numTmax";
            this.numTmax.Size = new System.Drawing.Size(100, 20);
            this.numTmax.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numTmax.Value = new decimal(new int[] { 85, 0, 0, 0 });
            //
            // lblMeasInt
            //
            this.lblMeasInt.AutoSize = true;
            this.lblMeasInt.Location = new System.Drawing.Point(10, 196);
            this.lblMeasInt.Name = "lblMeasInt";
            this.lblMeasInt.Text = "Measure every (ms):";
            //
            // numMeasInt
            //
            this.numMeasInt.Increment = new decimal(new int[] { 100, 0, 0, 0 });
            this.numMeasInt.Location = new System.Drawing.Point(180, 193);
            this.numMeasInt.Maximum = new decimal(new int[] { 10000, 0, 0, 0 });
            this.numMeasInt.Minimum = new decimal(new int[] { 500, 0, 0, 0 });
            this.numMeasInt.Name = "numMeasInt";
            this.numMeasInt.Size = new System.Drawing.Size(100, 20);
            this.numMeasInt.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numMeasInt.Value = new decimal(new int[] { 1000, 0, 0, 0 });
            //
            // grpFixed
            //
            this.grpFixed.Controls.Add(this.chkFixed);
            this.grpFixed.Controls.Add(this.lblHoldV);
            this.grpFixed.Controls.Add(this.numHoldV);
            this.grpFixed.Controls.Add(this.lblHeatT);
            this.grpFixed.Controls.Add(this.numHeatT);
            this.grpFixed.Controls.Add(this.lblCoolT);
            this.grpFixed.Controls.Add(this.numCoolT);
            this.grpFixed.Location = new System.Drawing.Point(10, 352);
            this.grpFixed.Name = "grpFixed";
            this.grpFixed.Size = new System.Drawing.Size(300, 105);
            this.grpFixed.TabStop = false;
            this.grpFixed.Text = "Fast mode: fixed Peltier voltage (heat, then cool)";
            //
            // chkFixed
            //
            this.chkFixed.AutoSize = true;
            this.chkFixed.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold);
            this.chkFixed.Location = new System.Drawing.Point(10, 20);
            this.chkFixed.Name = "chkFixed";
            this.chkFixed.Text = "Use fast mode (ignores the ramp above)";
            this.chkFixed.UseVisualStyleBackColor = true;
            //
            // lblHoldV
            //
            this.lblHoldV.AutoSize = true;
            this.lblHoldV.Location = new System.Drawing.Point(10, 45);
            this.lblHoldV.Name = "lblHoldV";
            this.lblHoldV.Text = "Peltier voltage (V, <= 8):";
            //
            // numHoldV
            //
            this.numHoldV.DecimalPlaces = 2;
            this.numHoldV.Increment = new decimal(new int[] { 5, 0, 0, 65536 });
            this.numHoldV.Location = new System.Drawing.Point(180, 42);
            this.numHoldV.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numHoldV.Name = "numHoldV";
            this.numHoldV.Size = new System.Drawing.Size(100, 20);
            this.numHoldV.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numHoldV.Value = new decimal(new int[] { 6, 0, 0, 0 });
            //
            // lblHeatT
            //
            this.lblHeatT.AutoSize = true;
            this.lblHeatT.Location = new System.Drawing.Point(10, 66);
            this.lblHeatT.Name = "lblHeatT";
            this.lblHeatT.Text = "Max heating time (s):";
            //
            // numHeatT
            //
            this.numHeatT.Location = new System.Drawing.Point(180, 63);
            this.numHeatT.Maximum = new decimal(new int[] { 1800, 0, 0, 0 });
            this.numHeatT.Minimum = new decimal(new int[] { 5, 0, 0, 0 });
            this.numHeatT.Name = "numHeatT";
            this.numHeatT.Size = new System.Drawing.Size(100, 20);
            this.numHeatT.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numHeatT.Value = new decimal(new int[] { 120, 0, 0, 0 });
            //
            // lblCoolT
            //
            this.lblCoolT.AutoSize = true;
            this.lblCoolT.Location = new System.Drawing.Point(10, 87);
            this.lblCoolT.Name = "lblCoolT";
            this.lblCoolT.Text = "Cooling record time (s):";
            //
            // numCoolT
            //
            this.numCoolT.Location = new System.Drawing.Point(180, 84);
            this.numCoolT.Maximum = new decimal(new int[] { 1800, 0, 0, 0 });
            this.numCoolT.Minimum = new decimal(new int[] { 5, 0, 0, 0 });
            this.numCoolT.Name = "numCoolT";
            this.numCoolT.Size = new System.Drawing.Size(100, 20);
            this.numCoolT.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numCoolT.Value = new decimal(new int[] { 120, 0, 0, 0 });
            //
            // grpFile
            //
            this.grpFile.Controls.Add(this.txtFile);
            this.grpFile.Controls.Add(this.btnBrowse);
            this.grpFile.Location = new System.Drawing.Point(10, 462);
            this.grpFile.Name = "grpFile";
            this.grpFile.Size = new System.Drawing.Size(300, 80);
            this.grpFile.TabStop = false;
            this.grpFile.Text = "Output file";
            //
            // txtFile
            //
            this.txtFile.Location = new System.Drawing.Point(10, 22);
            this.txtFile.Name = "txtFile";
            this.txtFile.Size = new System.Drawing.Size(280, 20);
            //
            // btnBrowse
            //
            this.btnBrowse.Location = new System.Drawing.Point(10, 48);
            this.btnBrowse.Name = "btnBrowse";
            this.btnBrowse.Size = new System.Drawing.Size(280, 24);
            this.btnBrowse.Text = "Browse...";
            this.btnBrowse.UseVisualStyleBackColor = true;
            this.btnBrowse.Click += new System.EventHandler(this.btnBrowse_Click);
            //
            // btnStart
            //
            this.btnStart.BackColor = System.Drawing.Color.FromArgb(((int)(((byte)(200)))), ((int)(((byte)(240)))), ((int)(((byte)(200)))));
            this.btnStart.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold);
            this.btnStart.Location = new System.Drawing.Point(10, 550);
            this.btnStart.Name = "btnStart";
            this.btnStart.Size = new System.Drawing.Size(145, 40);
            this.btnStart.Text = "START R(T)";
            this.btnStart.UseVisualStyleBackColor = false;
            this.btnStart.Click += new System.EventHandler(this.btnStart_Click);
            //
            // btnStop
            //
            this.btnStop.BackColor = System.Drawing.Color.FromArgb(((int)(((byte)(245)))), ((int)(((byte)(200)))), ((int)(((byte)(200)))));
            this.btnStop.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold);
            this.btnStop.Location = new System.Drawing.Point(165, 550);
            this.btnStop.Name = "btnStop";
            this.btnStop.Size = new System.Drawing.Size(145, 40);
            this.btnStop.Text = "STOP";
            this.btnStop.UseVisualStyleBackColor = false;
            this.btnStop.Click += new System.EventHandler(this.btnStop_Click);
            //
            // grpManual
            //
            this.grpManual.Controls.Add(this.lblManualV);
            this.grpManual.Controls.Add(this.numManualV);
            this.grpManual.Controls.Add(this.btnOutOn);
            this.grpManual.Controls.Add(this.btnOutOff);
            this.grpManual.Controls.Add(this.btnReadT);
            this.grpManual.Location = new System.Drawing.Point(10, 598);
            this.grpManual.Name = "grpManual";
            this.grpManual.Size = new System.Drawing.Size(300, 120);
            this.grpManual.TabStop = false;
            this.grpManual.Text = "Manual control";
            //
            // lblManualV
            //
            this.lblManualV.AutoSize = true;
            this.lblManualV.Location = new System.Drawing.Point(10, 26);
            this.lblManualV.Name = "lblManualV";
            this.lblManualV.Text = "Peltier voltage for ON (V):";
            //
            // numManualV
            //
            this.numManualV.DecimalPlaces = 2;
            this.numManualV.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numManualV.Location = new System.Drawing.Point(180, 23);
            this.numManualV.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numManualV.Name = "numManualV";
            this.numManualV.Size = new System.Drawing.Size(100, 20);
            this.numManualV.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            //
            // btnOutOn
            //
            this.btnOutOn.Location = new System.Drawing.Point(10, 52);
            this.btnOutOn.Name = "btnOutOn";
            this.btnOutOn.Size = new System.Drawing.Size(135, 26);
            this.btnOutOn.Text = "PSU output ON";
            this.btnOutOn.UseVisualStyleBackColor = true;
            this.btnOutOn.Click += new System.EventHandler(this.btnOutOn_Click);
            //
            // btnOutOff
            //
            this.btnOutOff.Location = new System.Drawing.Point(155, 52);
            this.btnOutOff.Name = "btnOutOff";
            this.btnOutOff.Size = new System.Drawing.Size(135, 26);
            this.btnOutOff.Text = "PSU output OFF";
            this.btnOutOff.UseVisualStyleBackColor = true;
            this.btnOutOff.Click += new System.EventHandler(this.btnOutOff_Click);
            //
            // btnReadT
            //
            this.btnReadT.Location = new System.Drawing.Point(10, 85);
            this.btnReadT.Name = "btnReadT";
            this.btnReadT.Size = new System.Drawing.Size(280, 26);
            this.btnReadT.Text = "Read PT-1000 temperature";
            this.btnReadT.UseVisualStyleBackColor = true;
            this.btnReadT.Click += new System.EventHandler(this.btnReadT_Click);
            //
            // chart
            //
            this.chart.Anchor = ((System.Windows.Forms.AnchorStyles)((((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Bottom)
            | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.chart.Location = new System.Drawing.Point(320, 10);
            this.chart.Name = "chart";
            this.chart.Size = new System.Drawing.Size(950, 580);
            //
            // lblLive
            //
            this.lblLive.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Bottom | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.lblLive.Font = new System.Drawing.Font("Consolas", 9F);
            this.lblLive.Location = new System.Drawing.Point(320, 596);
            this.lblLive.Name = "lblLive";
            this.lblLive.Size = new System.Drawing.Size(950, 18);
            this.lblLive.Text = "-";
            //
            // txtLog
            //
            this.txtLog.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Bottom | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.txtLog.BackColor = System.Drawing.SystemColors.Window;
            this.txtLog.Font = new System.Drawing.Font("Consolas", 8.5F);
            this.txtLog.Location = new System.Drawing.Point(320, 618);
            this.txtLog.Multiline = true;
            this.txtLog.Name = "txtLog";
            this.txtLog.ReadOnly = true;
            this.txtLog.ScrollBars = System.Windows.Forms.ScrollBars.Vertical;
            this.txtLog.Size = new System.Drawing.Size(950, 100);
            //
            // RTForm
            //
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(1280, 728);
            this.Controls.Add(this.grpSample);
            this.Controls.Add(this.grpPeltier);
            this.Controls.Add(this.grpFixed);
            this.Controls.Add(this.grpFile);
            this.Controls.Add(this.btnStart);
            this.Controls.Add(this.btnStop);
            this.Controls.Add(this.grpManual);
            this.Controls.Add(this.chart);
            this.Controls.Add(this.lblLive);
            this.Controls.Add(this.txtLog);
            this.MinimumSize = new System.Drawing.Size(1000, 767);
            this.Name = "RTForm";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterParent;
            this.Text = "Neuromorph control - Task 3: R(T) measurement";
            this.grpSample.ResumeLayout(false);
            this.grpSample.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numDrive)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numRs)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numSamples)).EndInit();
            this.grpPeltier.ResumeLayout(false);
            this.grpPeltier.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numPStart)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPMax)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPStep)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPInterval)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPCurr)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numTmax)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numMeasInt)).EndInit();
            this.grpFixed.ResumeLayout(false);
            this.grpFixed.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numHoldV)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numHeatT)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCoolT)).EndInit();
            this.grpFile.ResumeLayout(false);
            this.grpFile.PerformLayout();
            this.grpManual.ResumeLayout(false);
            this.grpManual.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numManualV)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.chart)).EndInit();
            this.ResumeLayout(false);
        }

        #endregion

        private System.Windows.Forms.GroupBox grpSample;
        private System.Windows.Forms.Label lblDrive;
        private System.Windows.Forms.NumericUpDown numDrive;
        private System.Windows.Forms.Label lblRs;
        private System.Windows.Forms.NumericUpDown numRs;
        private System.Windows.Forms.Label lblSamples;
        private System.Windows.Forms.NumericUpDown numSamples;
        private System.Windows.Forms.GroupBox grpPeltier;
        private System.Windows.Forms.Label lblPStart;
        private System.Windows.Forms.NumericUpDown numPStart;
        private System.Windows.Forms.Label lblPMax;
        private System.Windows.Forms.NumericUpDown numPMax;
        private System.Windows.Forms.Label lblPStep;
        private System.Windows.Forms.NumericUpDown numPStep;
        private System.Windows.Forms.Label lblPInterval;
        private System.Windows.Forms.NumericUpDown numPInterval;
        private System.Windows.Forms.Label lblPCurr;
        private System.Windows.Forms.NumericUpDown numPCurr;
        private System.Windows.Forms.Label lblTmax;
        private System.Windows.Forms.NumericUpDown numTmax;
        private System.Windows.Forms.Label lblMeasInt;
        private System.Windows.Forms.NumericUpDown numMeasInt;
        private System.Windows.Forms.GroupBox grpFixed;
        private System.Windows.Forms.CheckBox chkFixed;
        private System.Windows.Forms.Label lblHoldV;
        private System.Windows.Forms.NumericUpDown numHoldV;
        private System.Windows.Forms.Label lblHeatT;
        private System.Windows.Forms.NumericUpDown numHeatT;
        private System.Windows.Forms.Label lblCoolT;
        private System.Windows.Forms.NumericUpDown numCoolT;
        private System.Windows.Forms.GroupBox grpFile;
        private System.Windows.Forms.TextBox txtFile;
        private System.Windows.Forms.Button btnBrowse;
        private System.Windows.Forms.Button btnStart;
        private System.Windows.Forms.Button btnStop;
        private System.Windows.Forms.GroupBox grpManual;
        private System.Windows.Forms.Label lblManualV;
        private System.Windows.Forms.NumericUpDown numManualV;
        private System.Windows.Forms.Button btnOutOn;
        private System.Windows.Forms.Button btnOutOff;
        private System.Windows.Forms.Button btnReadT;
        private System.Windows.Forms.DataVisualization.Charting.Chart chart;
        private System.Windows.Forms.Label lblLive;
        private System.Windows.Forms.TextBox txtLog;
    }
}
