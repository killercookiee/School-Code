namespace neuromorph_control
{
    partial class Form1
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            System.Windows.Forms.DataVisualization.Charting.ChartArea caIV = new System.Windows.Forms.DataVisualization.Charting.ChartArea();
            System.Windows.Forms.DataVisualization.Charting.ChartArea caTime = new System.Windows.Forms.DataVisualization.Charting.ChartArea();
            System.Windows.Forms.DataVisualization.Charting.Legend legend1 = new System.Windows.Forms.DataVisualization.Charting.Legend();
            System.Windows.Forms.DataVisualization.Charting.Series sIV = new System.Windows.Forms.DataVisualization.Charting.Series();
            System.Windows.Forms.DataVisualization.Charting.Series sVset = new System.Windows.Forms.DataVisualization.Charting.Series();
            System.Windows.Forms.DataVisualization.Charting.Series sAI0 = new System.Windows.Forms.DataVisualization.Charting.Series();
            System.Windows.Forms.DataVisualization.Charting.Series sAI1 = new System.Windows.Forms.DataVisualization.Charting.Series();
            this.grpDaq = new System.Windows.Forms.GroupBox();
            this.lblDevice = new System.Windows.Forms.Label();
            this.txtDevice = new System.Windows.Forms.TextBox();
            this.btnTestDaq = new System.Windows.Forms.Button();
            this.lblDaqStatus = new System.Windows.Forms.Label();
            this.grpSweep = new System.Windows.Forms.GroupBox();
            this.lblVmin = new System.Windows.Forms.Label();
            this.numVmin = new System.Windows.Forms.NumericUpDown();
            this.lblVmax = new System.Windows.Forms.Label();
            this.numVmax = new System.Windows.Forms.NumericUpDown();
            this.lblStep = new System.Windows.Forms.Label();
            this.numStep = new System.Windows.Forms.NumericUpDown();
            this.lblInterval = new System.Windows.Forms.Label();
            this.numInterval = new System.Windows.Forms.NumericUpDown();
            this.lblRs = new System.Windows.Forms.Label();
            this.numRs = new System.Windows.Forms.NumericUpDown();
            this.lblCycles = new System.Windows.Forms.Label();
            this.numCycles = new System.Windows.Forms.NumericUpDown();
            this.lblSamples = new System.Windows.Forms.Label();
            this.numSamples = new System.Windows.Forms.NumericUpDown();
            this.lblAiRange = new System.Windows.Forms.Label();
            this.cmbAiRange = new System.Windows.Forms.ComboBox();
            this.grpFile = new System.Windows.Forms.GroupBox();
            this.txtFile = new System.Windows.Forms.TextBox();
            this.btnBrowse = new System.Windows.Forms.Button();
            this.btnNewName = new System.Windows.Forms.Button();
            this.btnStart = new System.Windows.Forms.Button();
            this.btnStop = new System.Windows.Forms.Button();
            this.btnClear = new System.Windows.Forms.Button();
            this.btnRT = new System.Windows.Forms.Button();
            this.grpPsu = new System.Windows.Forms.GroupBox();
            this.cmbPsu = new System.Windows.Forms.ComboBox();
            this.btnPsuScan = new System.Windows.Forms.Button();
            this.btnPsuIdn = new System.Windows.Forms.Button();
            this.lblPsuIdn = new System.Windows.Forms.Label();
            this.lblPsuV = new System.Windows.Forms.Label();
            this.numPsuV = new System.Windows.Forms.NumericUpDown();
            this.lblPsuI = new System.Windows.Forms.Label();
            this.numPsuI = new System.Windows.Forms.NumericUpDown();
            this.btnPsuApply = new System.Windows.Forms.Button();
            this.btnPsuOn = new System.Windows.Forms.Button();
            this.btnPsuOff = new System.Windows.Forms.Button();
            this.chart = new System.Windows.Forms.DataVisualization.Charting.Chart();
            this.lblLive = new System.Windows.Forms.Label();
            this.lblFit = new System.Windows.Forms.Label();
            this.txtLog = new System.Windows.Forms.TextBox();
            this.grpDaq.SuspendLayout();
            this.grpSweep.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numVmin)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numVmax)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numStep)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numInterval)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numRs)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCycles)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numSamples)).BeginInit();
            this.grpFile.SuspendLayout();
            this.grpPsu.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numPsuV)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPsuI)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.chart)).BeginInit();
            this.SuspendLayout();
            //
            // grpDaq
            //
            this.grpDaq.Controls.Add(this.lblDevice);
            this.grpDaq.Controls.Add(this.txtDevice);
            this.grpDaq.Controls.Add(this.btnTestDaq);
            this.grpDaq.Controls.Add(this.lblDaqStatus);
            this.grpDaq.Location = new System.Drawing.Point(10, 10);
            this.grpDaq.Name = "grpDaq";
            this.grpDaq.Size = new System.Drawing.Size(300, 85);
            this.grpDaq.TabIndex = 0;
            this.grpDaq.TabStop = false;
            this.grpDaq.Text = "myDAQ";
            //
            // lblDevice
            //
            this.lblDevice.AutoSize = true;
            this.lblDevice.Location = new System.Drawing.Point(10, 26);
            this.lblDevice.Name = "lblDevice";
            this.lblDevice.Text = "Device name:";
            //
            // txtDevice
            //
            this.txtDevice.Location = new System.Drawing.Point(100, 23);
            this.txtDevice.Name = "txtDevice";
            this.txtDevice.Size = new System.Drawing.Size(95, 20);
            this.txtDevice.TabIndex = 1;
            this.txtDevice.Text = "myDAQ1";
            //
            // btnTestDaq
            //
            this.btnTestDaq.Location = new System.Drawing.Point(205, 21);
            this.btnTestDaq.Name = "btnTestDaq";
            this.btnTestDaq.Size = new System.Drawing.Size(85, 24);
            this.btnTestDaq.TabIndex = 2;
            this.btnTestDaq.Text = "Test";
            this.btnTestDaq.UseVisualStyleBackColor = true;
            this.btnTestDaq.Click += new System.EventHandler(this.btnTestDaq_Click);
            //
            // lblDaqStatus
            //
            this.lblDaqStatus.Location = new System.Drawing.Point(10, 56);
            this.lblDaqStatus.Name = "lblDaqStatus";
            this.lblDaqStatus.Size = new System.Drawing.Size(280, 18);
            this.lblDaqStatus.Text = "Not tested";
            //
            // grpSweep
            //
            this.grpSweep.Controls.Add(this.lblVmin);
            this.grpSweep.Controls.Add(this.numVmin);
            this.grpSweep.Controls.Add(this.lblVmax);
            this.grpSweep.Controls.Add(this.numVmax);
            this.grpSweep.Controls.Add(this.lblStep);
            this.grpSweep.Controls.Add(this.numStep);
            this.grpSweep.Controls.Add(this.lblInterval);
            this.grpSweep.Controls.Add(this.numInterval);
            this.grpSweep.Controls.Add(this.lblRs);
            this.grpSweep.Controls.Add(this.numRs);
            this.grpSweep.Controls.Add(this.lblCycles);
            this.grpSweep.Controls.Add(this.numCycles);
            this.grpSweep.Controls.Add(this.lblSamples);
            this.grpSweep.Controls.Add(this.numSamples);
            this.grpSweep.Controls.Add(this.lblAiRange);
            this.grpSweep.Controls.Add(this.cmbAiRange);
            this.grpSweep.Location = new System.Drawing.Point(10, 100);
            this.grpSweep.Name = "grpSweep";
            this.grpSweep.Size = new System.Drawing.Size(300, 255);
            this.grpSweep.TabIndex = 1;
            this.grpSweep.TabStop = false;
            this.grpSweep.Text = "I(V) sweep parameters";
            //
            // lblVmin
            //
            this.lblVmin.AutoSize = true;
            this.lblVmin.Location = new System.Drawing.Point(10, 28);
            this.lblVmin.Name = "lblVmin";
            this.lblVmin.Text = "V min (V):";
            //
            // numVmin
            //
            this.numVmin.DecimalPlaces = 3;
            this.numVmin.Increment = new decimal(new int[] { 5, 0, 0, 131072 });
            this.numVmin.Location = new System.Drawing.Point(180, 25);
            this.numVmin.Maximum = new decimal(new int[] { 10, 0, 0, 0 });
            this.numVmin.Minimum = new decimal(new int[] { 10, 0, 0, -2147483648 });
            this.numVmin.Name = "numVmin";
            this.numVmin.Size = new System.Drawing.Size(100, 20);
            this.numVmin.TabIndex = 0;
            this.numVmin.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numVmin.Value = new decimal(new int[] { 1, 0, 0, -2147483648 });
            //
            // lblVmax
            //
            this.lblVmax.AutoSize = true;
            this.lblVmax.Location = new System.Drawing.Point(10, 56);
            this.lblVmax.Name = "lblVmax";
            this.lblVmax.Text = "V max (V):";
            //
            // numVmax
            //
            this.numVmax.DecimalPlaces = 3;
            this.numVmax.Increment = new decimal(new int[] { 5, 0, 0, 131072 });
            this.numVmax.Location = new System.Drawing.Point(180, 53);
            this.numVmax.Maximum = new decimal(new int[] { 10, 0, 0, 0 });
            this.numVmax.Minimum = new decimal(new int[] { 10, 0, 0, -2147483648 });
            this.numVmax.Name = "numVmax";
            this.numVmax.Size = new System.Drawing.Size(100, 20);
            this.numVmax.TabIndex = 1;
            this.numVmax.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numVmax.Value = new decimal(new int[] { 1, 0, 0, 0 });
            //
            // lblStep
            //
            this.lblStep.AutoSize = true;
            this.lblStep.Location = new System.Drawing.Point(10, 84);
            this.lblStep.Name = "lblStep";
            this.lblStep.Text = "Step (V):";
            //
            // numStep
            //
            this.numStep.DecimalPlaces = 3;
            this.numStep.Increment = new decimal(new int[] { 1, 0, 0, 131072 });
            this.numStep.Location = new System.Drawing.Point(180, 81);
            this.numStep.Maximum = new decimal(new int[] { 2, 0, 0, 0 });
            this.numStep.Minimum = new decimal(new int[] { 1, 0, 0, 196608 });
            this.numStep.Name = "numStep";
            this.numStep.Size = new System.Drawing.Size(100, 20);
            this.numStep.TabIndex = 2;
            this.numStep.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numStep.Value = new decimal(new int[] { 5, 0, 0, 131072 });
            //
            // lblInterval
            //
            this.lblInterval.AutoSize = true;
            this.lblInterval.Location = new System.Drawing.Point(10, 112);
            this.lblInterval.Name = "lblInterval";
            this.lblInterval.Text = "Timer interval (ms):";
            //
            // numInterval
            //
            this.numInterval.Increment = new decimal(new int[] { 10, 0, 0, 0 });
            this.numInterval.Location = new System.Drawing.Point(180, 109);
            this.numInterval.Maximum = new decimal(new int[] { 10000, 0, 0, 0 });
            this.numInterval.Minimum = new decimal(new int[] { 20, 0, 0, 0 });
            this.numInterval.Name = "numInterval";
            this.numInterval.Size = new System.Drawing.Size(100, 20);
            this.numInterval.TabIndex = 3;
            this.numInterval.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numInterval.Value = new decimal(new int[] { 100, 0, 0, 0 });
            //
            // lblRs
            //
            this.lblRs.AutoSize = true;
            this.lblRs.Location = new System.Drawing.Point(10, 140);
            this.lblRs.Name = "lblRs";
            this.lblRs.Text = "Series resistance Rs (Ohm):";
            //
            // numRs
            //
            this.numRs.DecimalPlaces = 1;
            this.numRs.Increment = new decimal(new int[] { 100, 0, 0, 0 });
            this.numRs.Location = new System.Drawing.Point(180, 137);
            this.numRs.Maximum = new decimal(new int[] { 10000000, 0, 0, 0 });
            this.numRs.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            this.numRs.Name = "numRs";
            this.numRs.Size = new System.Drawing.Size(100, 20);
            this.numRs.TabIndex = 4;
            this.numRs.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numRs.Value = new decimal(new int[] { 2170, 0, 0, 0 });
            //
            // lblCycles
            //
            this.lblCycles.AutoSize = true;
            this.lblCycles.Location = new System.Drawing.Point(10, 168);
            this.lblCycles.Name = "lblCycles";
            this.lblCycles.Text = "Number of cycles:";
            //
            // numCycles
            //
            this.numCycles.Location = new System.Drawing.Point(180, 165);
            this.numCycles.Maximum = new decimal(new int[] { 100, 0, 0, 0 });
            this.numCycles.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            this.numCycles.Name = "numCycles";
            this.numCycles.Size = new System.Drawing.Size(100, 20);
            this.numCycles.TabIndex = 5;
            this.numCycles.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numCycles.Value = new decimal(new int[] { 1, 0, 0, 0 });
            //
            // lblSamples
            //
            this.lblSamples.AutoSize = true;
            this.lblSamples.Location = new System.Drawing.Point(10, 196);
            this.lblSamples.Name = "lblSamples";
            this.lblSamples.Text = "Samples averaged / point:";
            //
            // numSamples
            //
            this.numSamples.Location = new System.Drawing.Point(180, 193);
            this.numSamples.Maximum = new decimal(new int[] { 1000, 0, 0, 0 });
            this.numSamples.Minimum = new decimal(new int[] { 2, 0, 0, 0 });
            this.numSamples.Name = "numSamples";
            this.numSamples.Size = new System.Drawing.Size(100, 20);
            this.numSamples.TabIndex = 6;
            this.numSamples.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numSamples.Value = new decimal(new int[] { 20, 0, 0, 0 });
            //
            // lblAiRange
            //
            this.lblAiRange.AutoSize = true;
            this.lblAiRange.Location = new System.Drawing.Point(10, 224);
            this.lblAiRange.Name = "lblAiRange";
            this.lblAiRange.Text = "AI input range:";
            //
            // cmbAiRange
            //
            this.cmbAiRange.DropDownStyle = System.Windows.Forms.ComboBoxStyle.DropDownList;
            this.cmbAiRange.Items.AddRange(new object[] {
            "+-10 V",
            "+-2 V"});
            this.cmbAiRange.Location = new System.Drawing.Point(180, 221);
            this.cmbAiRange.Name = "cmbAiRange";
            this.cmbAiRange.Size = new System.Drawing.Size(100, 21);
            this.cmbAiRange.TabIndex = 7;
            //
            // grpFile
            //
            this.grpFile.Controls.Add(this.txtFile);
            this.grpFile.Controls.Add(this.btnBrowse);
            this.grpFile.Controls.Add(this.btnNewName);
            this.grpFile.Location = new System.Drawing.Point(10, 360);
            this.grpFile.Name = "grpFile";
            this.grpFile.Size = new System.Drawing.Size(300, 80);
            this.grpFile.TabIndex = 2;
            this.grpFile.TabStop = false;
            this.grpFile.Text = "Output file (written at every timer tick)";
            //
            // txtFile
            //
            this.txtFile.Location = new System.Drawing.Point(10, 22);
            this.txtFile.Name = "txtFile";
            this.txtFile.Size = new System.Drawing.Size(280, 20);
            this.txtFile.TabIndex = 0;
            //
            // btnBrowse
            //
            this.btnBrowse.Location = new System.Drawing.Point(10, 48);
            this.btnBrowse.Name = "btnBrowse";
            this.btnBrowse.Size = new System.Drawing.Size(135, 24);
            this.btnBrowse.TabIndex = 1;
            this.btnBrowse.Text = "Browse...";
            this.btnBrowse.UseVisualStyleBackColor = true;
            this.btnBrowse.Click += new System.EventHandler(this.btnBrowse_Click);
            //
            // btnNewName
            //
            this.btnNewName.Location = new System.Drawing.Point(155, 48);
            this.btnNewName.Name = "btnNewName";
            this.btnNewName.Size = new System.Drawing.Size(135, 24);
            this.btnNewName.TabIndex = 2;
            this.btnNewName.Text = "New timestamp name";
            this.btnNewName.UseVisualStyleBackColor = true;
            this.btnNewName.Click += new System.EventHandler(this.btnNewName_Click);
            //
            // btnStart
            //
            this.btnStart.BackColor = System.Drawing.Color.FromArgb(((int)(((byte)(200)))), ((int)(((byte)(240)))), ((int)(((byte)(200)))));
            this.btnStart.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold);
            this.btnStart.Location = new System.Drawing.Point(10, 448);
            this.btnStart.Name = "btnStart";
            this.btnStart.Size = new System.Drawing.Size(145, 40);
            this.btnStart.TabIndex = 3;
            this.btnStart.Text = "START sweep";
            this.btnStart.UseVisualStyleBackColor = false;
            this.btnStart.Click += new System.EventHandler(this.btnStart_Click);
            //
            // btnStop
            //
            this.btnStop.BackColor = System.Drawing.Color.FromArgb(((int)(((byte)(245)))), ((int)(((byte)(200)))), ((int)(((byte)(200)))));
            this.btnStop.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold);
            this.btnStop.Location = new System.Drawing.Point(165, 448);
            this.btnStop.Name = "btnStop";
            this.btnStop.Size = new System.Drawing.Size(145, 40);
            this.btnStop.TabIndex = 4;
            this.btnStop.Text = "STOP";
            this.btnStop.UseVisualStyleBackColor = false;
            this.btnStop.Click += new System.EventHandler(this.btnStop_Click);
            //
            // btnClear
            //
            this.btnClear.Location = new System.Drawing.Point(10, 493);
            this.btnClear.Name = "btnClear";
            this.btnClear.Size = new System.Drawing.Size(145, 24);
            this.btnClear.TabIndex = 5;
            this.btnClear.Text = "Clear plot";
            this.btnClear.UseVisualStyleBackColor = true;
            this.btnClear.Click += new System.EventHandler(this.btnClear_Click);
            //
            // btnRT
            //
            this.btnRT.Font = new System.Drawing.Font("Segoe UI", 8.25F, System.Drawing.FontStyle.Bold);
            this.btnRT.Location = new System.Drawing.Point(165, 493);
            this.btnRT.Name = "btnRT";
            this.btnRT.Size = new System.Drawing.Size(145, 24);
            this.btnRT.TabIndex = 9;
            this.btnRT.Text = "Task 3: R(T) ...";
            this.btnRT.UseVisualStyleBackColor = true;
            this.btnRT.Click += new System.EventHandler(this.btnRT_Click);
            //
            // grpPsu
            //
            this.grpPsu.Controls.Add(this.cmbPsu);
            this.grpPsu.Controls.Add(this.btnPsuScan);
            this.grpPsu.Controls.Add(this.btnPsuIdn);
            this.grpPsu.Controls.Add(this.lblPsuIdn);
            this.grpPsu.Controls.Add(this.lblPsuV);
            this.grpPsu.Controls.Add(this.numPsuV);
            this.grpPsu.Controls.Add(this.lblPsuI);
            this.grpPsu.Controls.Add(this.numPsuI);
            this.grpPsu.Controls.Add(this.btnPsuApply);
            this.grpPsu.Controls.Add(this.btnPsuOn);
            this.grpPsu.Controls.Add(this.btnPsuOff);
            this.grpPsu.Location = new System.Drawing.Point(10, 525);
            this.grpPsu.Name = "grpPsu";
            this.grpPsu.Size = new System.Drawing.Size(300, 180);
            this.grpPsu.TabIndex = 6;
            this.grpPsu.TabStop = false;
            this.grpPsu.Text = "Power supply - Siglent SPD (Peltier, Task 3)";
            //
            // cmbPsu
            //
            this.cmbPsu.Location = new System.Drawing.Point(10, 22);
            this.cmbPsu.Name = "cmbPsu";
            this.cmbPsu.Size = new System.Drawing.Size(200, 21);
            this.cmbPsu.TabIndex = 0;
            this.cmbPsu.Text = "USB0::0xF4EC::0x1410::SPD1XECC800033::INSTR";
            //
            // btnPsuScan
            //
            this.btnPsuScan.Location = new System.Drawing.Point(215, 21);
            this.btnPsuScan.Name = "btnPsuScan";
            this.btnPsuScan.Size = new System.Drawing.Size(75, 23);
            this.btnPsuScan.TabIndex = 1;
            this.btnPsuScan.Text = "Scan";
            this.btnPsuScan.UseVisualStyleBackColor = true;
            this.btnPsuScan.Click += new System.EventHandler(this.btnPsuScan_Click);
            //
            // btnPsuIdn
            //
            this.btnPsuIdn.Location = new System.Drawing.Point(10, 50);
            this.btnPsuIdn.Name = "btnPsuIdn";
            this.btnPsuIdn.Size = new System.Drawing.Size(75, 23);
            this.btnPsuIdn.TabIndex = 2;
            this.btnPsuIdn.Text = "*IDN?";
            this.btnPsuIdn.UseVisualStyleBackColor = true;
            this.btnPsuIdn.Click += new System.EventHandler(this.btnPsuIdn_Click);
            //
            // lblPsuIdn
            //
            this.lblPsuIdn.AutoEllipsis = true;
            this.lblPsuIdn.Location = new System.Drawing.Point(90, 54);
            this.lblPsuIdn.Name = "lblPsuIdn";
            this.lblPsuIdn.Size = new System.Drawing.Size(200, 18);
            this.lblPsuIdn.Text = "-";
            //
            // lblPsuV
            //
            this.lblPsuV.AutoSize = true;
            this.lblPsuV.Location = new System.Drawing.Point(10, 87);
            this.lblPsuV.Name = "lblPsuV";
            this.lblPsuV.Text = "Voltage (V):";
            //
            // numPsuV
            //
            this.numPsuV.DecimalPlaces = 3;
            this.numPsuV.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPsuV.Location = new System.Drawing.Point(110, 84);
            this.numPsuV.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numPsuV.Name = "numPsuV";
            this.numPsuV.Size = new System.Drawing.Size(75, 20);
            this.numPsuV.TabIndex = 3;
            this.numPsuV.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            //
            // lblPsuI
            //
            this.lblPsuI.AutoSize = true;
            this.lblPsuI.Location = new System.Drawing.Point(10, 115);
            this.lblPsuI.Name = "lblPsuI";
            this.lblPsuI.Text = "Current limit (A):";
            //
            // numPsuI
            //
            this.numPsuI.DecimalPlaces = 3;
            this.numPsuI.Increment = new decimal(new int[] { 1, 0, 0, 65536 });
            this.numPsuI.Location = new System.Drawing.Point(110, 112);
            this.numPsuI.Maximum = new decimal(new int[] { 8, 0, 0, 0 });
            this.numPsuI.Name = "numPsuI";
            this.numPsuI.Size = new System.Drawing.Size(75, 20);
            this.numPsuI.TabIndex = 4;
            this.numPsuI.TextAlign = System.Windows.Forms.HorizontalAlignment.Right;
            this.numPsuI.Value = new decimal(new int[] { 1, 0, 0, 0 });
            //
            // btnPsuApply
            //
            this.btnPsuApply.Location = new System.Drawing.Point(195, 83);
            this.btnPsuApply.Name = "btnPsuApply";
            this.btnPsuApply.Size = new System.Drawing.Size(95, 52);
            this.btnPsuApply.TabIndex = 5;
            this.btnPsuApply.Text = "Apply V / I";
            this.btnPsuApply.UseVisualStyleBackColor = true;
            this.btnPsuApply.Click += new System.EventHandler(this.btnPsuApply_Click);
            //
            // btnPsuOn
            //
            this.btnPsuOn.Location = new System.Drawing.Point(10, 143);
            this.btnPsuOn.Name = "btnPsuOn";
            this.btnPsuOn.Size = new System.Drawing.Size(135, 26);
            this.btnPsuOn.TabIndex = 6;
            this.btnPsuOn.Text = "Output ON";
            this.btnPsuOn.UseVisualStyleBackColor = true;
            this.btnPsuOn.Click += new System.EventHandler(this.btnPsuOn_Click);
            //
            // btnPsuOff
            //
            this.btnPsuOff.Location = new System.Drawing.Point(155, 143);
            this.btnPsuOff.Name = "btnPsuOff";
            this.btnPsuOff.Size = new System.Drawing.Size(135, 26);
            this.btnPsuOff.TabIndex = 7;
            this.btnPsuOff.Text = "Output OFF";
            this.btnPsuOff.UseVisualStyleBackColor = true;
            this.btnPsuOff.Click += new System.EventHandler(this.btnPsuOff_Click);
            //
            // chart
            //
            this.chart.Anchor = ((System.Windows.Forms.AnchorStyles)((((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Bottom)
            | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            caIV.AxisX.IsStartedFromZero = false;
            caIV.AxisX.LabelStyle.Format = "0.###";
            caIV.AxisX.MajorGrid.LineColor = System.Drawing.Color.Gainsboro;
            caIV.AxisX.Title = "V_bias (V)";
            caIV.AxisY.LabelStyle.Format = "0.###";
            caIV.AxisY.MajorGrid.LineColor = System.Drawing.Color.Gainsboro;
            caIV.AxisY.Title = "I (mA)";
            caIV.Name = "IV";
            caTime.AxisX.LabelStyle.Format = "0.#";
            caTime.AxisX.MajorGrid.LineColor = System.Drawing.Color.Gainsboro;
            caTime.AxisX.Title = "t (s)";
            caTime.AxisY.LabelStyle.Format = "0.###";
            caTime.AxisY.MajorGrid.LineColor = System.Drawing.Color.Gainsboro;
            caTime.AxisY.Title = "Voltage (V)";
            caTime.Name = "Time";
            this.chart.ChartAreas.Add(caIV);
            this.chart.ChartAreas.Add(caTime);
            legend1.Docking = System.Windows.Forms.DataVisualization.Charting.Docking.Top;
            legend1.Name = "Legend";
            this.chart.Legends.Add(legend1);
            this.chart.Location = new System.Drawing.Point(320, 10);
            this.chart.Name = "chart";
            sIV.ChartArea = "IV";
            sIV.ChartType = System.Windows.Forms.DataVisualization.Charting.SeriesChartType.Line;
            sIV.Color = System.Drawing.Color.FromArgb(((int)(((byte)(31)))), ((int)(((byte)(119)))), ((int)(((byte)(180)))));
            sIV.Legend = "Legend";
            sIV.LegendText = "I(V_bias)";
            sIV.MarkerSize = 4;
            sIV.MarkerStyle = System.Windows.Forms.DataVisualization.Charting.MarkerStyle.Circle;
            sIV.Name = "IV";
            sVset.BorderDashStyle = System.Windows.Forms.DataVisualization.Charting.ChartDashStyle.Dash;
            sVset.ChartArea = "Time";
            sVset.ChartType = System.Windows.Forms.DataVisualization.Charting.SeriesChartType.Line;
            sVset.Color = System.Drawing.Color.Gray;
            sVset.Legend = "Legend";
            sVset.LegendText = "V_set (AO0)";
            sVset.Name = "Vset";
            sAI0.ChartArea = "Time";
            sAI0.ChartType = System.Windows.Forms.DataVisualization.Charting.SeriesChartType.Line;
            sAI0.Color = System.Drawing.Color.FromArgb(((int)(((byte)(214)))), ((int)(((byte)(39)))), ((int)(((byte)(40)))));
            sAI0.Legend = "Legend";
            sAI0.LegendText = "V_drive (AI0)";
            sAI0.Name = "AI0";
            sAI1.ChartArea = "Time";
            sAI1.ChartType = System.Windows.Forms.DataVisualization.Charting.SeriesChartType.Line;
            sAI1.Color = System.Drawing.Color.FromArgb(((int)(((byte)(44)))), ((int)(((byte)(160)))), ((int)(((byte)(44)))));
            sAI1.Legend = "Legend";
            sAI1.LegendText = "V_Rs (AI1)";
            sAI1.Name = "AI1";
            this.chart.Series.Add(sIV);
            this.chart.Series.Add(sVset);
            this.chart.Series.Add(sAI0);
            this.chart.Series.Add(sAI1);
            this.chart.Size = new System.Drawing.Size(950, 520);
            this.chart.TabIndex = 7;
            //
            // lblLive
            //
            this.lblLive.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Bottom | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.lblLive.Font = new System.Drawing.Font("Consolas", 9F);
            this.lblLive.Location = new System.Drawing.Point(320, 538);
            this.lblLive.Name = "lblLive";
            this.lblLive.Size = new System.Drawing.Size(950, 18);
            this.lblLive.Text = "-";
            //
            // lblFit
            //
            this.lblFit.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Bottom | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.lblFit.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold);
            this.lblFit.Location = new System.Drawing.Point(320, 560);
            this.lblFit.Name = "lblFit";
            this.lblFit.Size = new System.Drawing.Size(950, 20);
            this.lblFit.Text = "R from slope: -";
            //
            // txtLog
            //
            this.txtLog.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Bottom | System.Windows.Forms.AnchorStyles.Left)
            | System.Windows.Forms.AnchorStyles.Right)));
            this.txtLog.BackColor = System.Drawing.SystemColors.Window;
            this.txtLog.Font = new System.Drawing.Font("Consolas", 8.5F);
            this.txtLog.Location = new System.Drawing.Point(320, 585);
            this.txtLog.Multiline = true;
            this.txtLog.Name = "txtLog";
            this.txtLog.ReadOnly = true;
            this.txtLog.ScrollBars = System.Windows.Forms.ScrollBars.Vertical;
            this.txtLog.Size = new System.Drawing.Size(950, 120);
            this.txtLog.TabIndex = 8;
            //
            // Form1
            //
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(1280, 715);
            this.Controls.Add(this.grpDaq);
            this.Controls.Add(this.grpSweep);
            this.Controls.Add(this.grpFile);
            this.Controls.Add(this.btnStart);
            this.Controls.Add(this.btnStop);
            this.Controls.Add(this.btnClear);
            this.Controls.Add(this.btnRT);
            this.Controls.Add(this.grpPsu);
            this.Controls.Add(this.chart);
            this.Controls.Add(this.lblLive);
            this.Controls.Add(this.lblFit);
            this.Controls.Add(this.txtLog);
            this.MinimumSize = new System.Drawing.Size(1000, 754);
            this.Name = "Form1";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterScreen;
            this.Text = "Neuromorph control - I(V) measurement (myDAQ)";
            this.grpDaq.ResumeLayout(false);
            this.grpDaq.PerformLayout();
            this.grpSweep.ResumeLayout(false);
            this.grpSweep.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numVmin)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numVmax)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numStep)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numInterval)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numRs)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numCycles)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numSamples)).EndInit();
            this.grpFile.ResumeLayout(false);
            this.grpFile.PerformLayout();
            this.grpPsu.ResumeLayout(false);
            this.grpPsu.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numPsuV)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numPsuI)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.chart)).EndInit();
            this.ResumeLayout(false);
            this.PerformLayout();

        }

        #endregion

        private System.Windows.Forms.GroupBox grpDaq;
        private System.Windows.Forms.Label lblDevice;
        private System.Windows.Forms.TextBox txtDevice;
        private System.Windows.Forms.Button btnTestDaq;
        private System.Windows.Forms.Label lblDaqStatus;
        private System.Windows.Forms.GroupBox grpSweep;
        private System.Windows.Forms.Label lblVmin;
        private System.Windows.Forms.NumericUpDown numVmin;
        private System.Windows.Forms.Label lblVmax;
        private System.Windows.Forms.NumericUpDown numVmax;
        private System.Windows.Forms.Label lblStep;
        private System.Windows.Forms.NumericUpDown numStep;
        private System.Windows.Forms.Label lblInterval;
        private System.Windows.Forms.NumericUpDown numInterval;
        private System.Windows.Forms.Label lblRs;
        private System.Windows.Forms.NumericUpDown numRs;
        private System.Windows.Forms.Label lblCycles;
        private System.Windows.Forms.NumericUpDown numCycles;
        private System.Windows.Forms.Label lblSamples;
        private System.Windows.Forms.NumericUpDown numSamples;
        private System.Windows.Forms.Label lblAiRange;
        private System.Windows.Forms.ComboBox cmbAiRange;
        private System.Windows.Forms.GroupBox grpFile;
        private System.Windows.Forms.TextBox txtFile;
        private System.Windows.Forms.Button btnBrowse;
        private System.Windows.Forms.Button btnNewName;
        private System.Windows.Forms.Button btnStart;
        private System.Windows.Forms.Button btnStop;
        private System.Windows.Forms.Button btnClear;
        private System.Windows.Forms.Button btnRT;
        private System.Windows.Forms.GroupBox grpPsu;
        private System.Windows.Forms.ComboBox cmbPsu;
        private System.Windows.Forms.Button btnPsuScan;
        private System.Windows.Forms.Button btnPsuIdn;
        private System.Windows.Forms.Label lblPsuIdn;
        private System.Windows.Forms.Label lblPsuV;
        private System.Windows.Forms.NumericUpDown numPsuV;
        private System.Windows.Forms.Label lblPsuI;
        private System.Windows.Forms.NumericUpDown numPsuI;
        private System.Windows.Forms.Button btnPsuApply;
        private System.Windows.Forms.Button btnPsuOn;
        private System.Windows.Forms.Button btnPsuOff;
        private System.Windows.Forms.DataVisualization.Charting.Chart chart;
        private System.Windows.Forms.Label lblLive;
        private System.Windows.Forms.Label lblFit;
        private System.Windows.Forms.TextBox txtLog;
    }
}
