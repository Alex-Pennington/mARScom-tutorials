const title='Become an Alpha Tester',tag='ALPHA',doneAt=82.75;
const times=[0,12.8,23,34,50.45,63.5,74.7,90];
const names=['Who can help','Prepare','Version check','The test','When to stop','Mark results','Private report'];
const notes=[
 [0,'Can you try the guide?','The independent <b>GhostNet technical preview</b> needs a fresh pair of eyes. You can help without a radio.'],
 [4.28,'A spare computer','Use a clean machine you can restore. You’ll need a keyboard, a desktop browser and a local account with <b>sudo</b> access.'],
 [7.23,'Wait for an invitation','The project is still reviewing this test version. Follow the guide supplied with your invitation.'],
 [12.8,'Where did you get stuck?','Your first surprise is useful. Record what happened, even if you stop early or ask for help.'],
 [17,'Before you install','Test your restore plan first. Keep both blank report forms on another device or on paper.'],
 [20.1,'What changes?','Installation needs an internet connection. It changes the time service and disables ModemManager.'],
 [23,'Check both versions','Compare each full value with the candidate guide. Stop before installing if either value is missing or different.'],
 [27,'Then verify','After setup, check both versions again and verify the installed files. Record <b>V1</b> before restarting.'],
 [29,'No radio connected','Use <b>Local browser</b> and <b>No transmitter</b>. Keep all radio hardware disconnected throughout.'],
 [31.6,'Radio silence stays on','Leave real radio silence on. Stop immediately for a radio connection, a lock warning or real radio silence off.'],
 [34,'Will the edit stick?','Use the invented values on the test card. Record the four checks after each restart and after the edit.'],
 [40.25,'A practice message','Work only in the practice copy. Verify the badge and the band first. Use invented words.'],
 [43.15,'Expect a refusal','A local refusal is a pass. If a send question appears, press <kbd>n</kbd> to decline and stop.'],
 [46.05,'A separate test','Only after P10, disconnect external networking. Keep local loopback available and record what works.'],
 [50.45,'What if you stop?','A clear account of the first problem can help improve the software or guide. Let’s walk through an example.'],
 [55.9,'What should appear?','Here the badge and band are both present. The band confirms the <b>real station</b> is in radio silence.'],
 [58.63,'Suppose it differs','Imagine the badge appears but the band never confirms real radio silence. At ten seconds, <b>stop</b>.'],
 [63.5,'Record what happened','The check was attempted and the expected result was missing. Mark <b>P3</b> as <b>FAIL</b>.'],
 [65.92,'Leave later steps alone','Mark each untouched step <b>NOT RUN</b>. Record recovery separately in <b>R1</b>, even after a stop.'],
 [69,'What does BLOCKED mean?','Use <b>BLOCKED</b> when a missing prerequisite prevents you from trying the check.'],
 [74.7,'Your first difference','Write down the step, what you expected and what appeared. Include only short, sanitized screen text.'],
 [78.9,'Keep details private','Omit call signs, addresses, names, passwords, raw logs, screenshots and recordings.'],
 [81.48,'Did anyone help?','Record elapsed time and assistance. Even one hint counts. Use one invented test ID on both forms.'],
 [84.3,'Keep both forms private','Save them off the test computer before recovery. Wait for private return instructions.']
];
const stages=[
 [0,'home','TEST-A  /  MAIN'],[4.28,'kit','BEFORE YOU BEGIN'],[12.8,'prepare','PREPARATION'],
 [23,'versions','V1  /  GUIDE CHECKS'],[29,'restart','TEST-A  /  NO RADIO'],[34,'edit','PR1  /  TEST CARD'],
 [40.25,'ready','P4  /  NEW MESSAGE'],[43.15,'result','P5  /  LOCAL REFUSAL'],
 [46.05,'network','D1–D4  /  QUESTIONS'],[50.45,'off','P2  /  EXPECTED SCREEN'],
 [55.9,'active','P3  /  EXPECTED SCREEN'],[58.63,'example','EXAMPLE ONLY  /  P3'],
 [63.5,'record','EXAMPLE ONLY  /  EXTRA ROWS'],[69,'blocked','SEPARATE EXAMPLE'],
 [74.7,'sample','EXAMPLE ONLY  /  NOTES'],[82.75,'finish','AFTER THE ATTEMPT']
];
const cards={
 kit:['Independent technical preview','Could you test mARScom?',[
  [4.46,'COMPUTER','A clean, spare <b>x86-64</b> computer'],
  [5.28,'SYSTEM','Linux Mint <b>22.3</b> with a desktop browser'],
  [6.5,'RECOVERY','A tested way to restore the computer'],
  [9.42,'ACCESS','By invitation once the project is ready']
 ]],
 prepare:['What matters to us','Where does a new operator get stuck?',[
  [13.33,'OBSERVE','Follow the guide. Note the first difference.'],
  [16.99,'PLAN','Test your backup and recovery steps.'],
  [18.54,'RECORD','Keep both forms off the test computer.'],
  [20.48,'INSTALL','Expect downloads and system changes.']
 ]],
 versions:['Use the guide for your build','Compare both full version IDs',[
  [23.26,'INSTALLER','Check all <b>40 characters</b> before installing.'],
  [24.67,'INDEX','Check all <b>40 characters</b> here too.'],
  [26.15,'MISMATCH','Stop and record the first difference.'],
  [27.43,'AFTER SETUP','Recheck both IDs and the installed files.']
 ]],
 edit:['Invented station  /  TEST-A','Check again after the restart',[
  [34.1,'FIRST START','ARS address <b>TESTA</b> with FAR and NEXT'],
  [35.58,'EDIT','Change to <b>TESTZ</b> and remove FAR.'],
  [37.35,'AFTER RESTART','Look for <b>TESTZ</b> and <b>NEXT</b> only.'],
  [38.66,'COMPARE','Record all four station checks.']
 ]],
 network:['External network disconnected','What still works locally?',[
  [46.22,'D1  /  HELP','Can you open the screen and help?'],
  [46.84,'D2  /  PRACTICE','Do you get the same local refusal?'],
  [47.86,'D3  /  RESTART','Is real radio silence still on?'],
  [48.66,'D4  /  COMPARE','Do the four station checks match P10?']
 ]],
 example:['Hypothetical stop  /  test ID 042','What if only the badge appears?',[
  [58.78,'BADGE','<b>TRAINING</b> is visible on the right.'],
  [59.98,'AFTER 10 SEC','No confirmation of real radio silence.'],
  [61.59,'ACTION','<b class="flag">Stop here.</b> Leave the new message unopened.']
 ]],
 record:['Example report  /  test ID 042','One result for each check',[
  [63.62,'P2  /  OFF','<b>PASS</b> &nbsp; The row showed OFF.'],
  [64.23,'P3  /  ENTER','<b class="flag">FAIL</b> &nbsp; No confirmation within ten seconds.'],
  [66.04,'P4–P10, D1–D4','<b class="muted">NOT RUN</b> &nbsp; Stopped at P3.'],
  [67.43,'R1  /  RECOVERY','Record recovery separately.']
 ]],
 blocked:['Different example  /  prerequisite','Could you attempt the check?',[
  [69.42,'REQUIRED','A tested way to restore the computer'],
  [70.5,'MISSING','No recovery method available'],
  [72.34,'INSTALLATION','<b class="flag">BLOCKED</b> &nbsp; Do not begin the installation.']
 ]],
 sample:['Example report  /  test ID 042','The first difference',[
  [74.94,'STEP','P3 &nbsp; Enter Practice traffic'],
  [76.04,'EXPECTED','Real radio silence confirmed within 10 seconds.'],
  [77.61,'OBSERVED','“TRAINING” appeared. No confirmation.'],
  [80.67,'TIME AND HELP','18 minutes &nbsp; · &nbsp; One hint on opening setup']
 ]],
 finish:['Independent GhostNet technical preview','Keep your report private',[
  [82.94,'PR1 REPORT','<b>ID 042</b> &nbsp; Machine, setup, time and help'],
  [83.7,'EXTRA ROWS','<b>ID 042</b> &nbsp; Checks and recovery'],
  [85,'SAVE BOTH','Use another device or paper before restoring.'],
  [86.27,'RETURN','Wait for private instructions.']
 ]]
};
const markers={
 home:[[0,1],[1.55,1.84,0,0,1,66,325,183],[3.34,1]],
 restart:[[29,1],[30.61,2.14,650,720,440,642,424,24]],
 ready:[[40.25,1.65,0,0,211,167,576,141],[42.2,1]],
 result:[[43.15,2.33,0,720,10,613,320,22],[44.97,1.51,0,720,10,613,796,22]],
 off:[[50.45,1],[51.27,1.98,0,0,255,79,296,27],[54.94,1]],
 active:[[55.9,2.19,1280,0,1011,3,96,22],[57.25,2.19,1280,0,758,30,446,22]]
};
const cues=[];
