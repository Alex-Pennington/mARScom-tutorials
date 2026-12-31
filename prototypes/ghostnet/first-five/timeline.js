const title='Your First Five Minutes',tag='T02',doneAt=113;
const times=[0,12,20,41,60,80,99,120];
const names=['Start','Station setup','Enter practice','Compose','Local check','Restart','Leave practice'];
const notes=[
 [0,'A first practice check','For the independent <b>GhostNet</b> preview, first pass PR1 steps 1–6 and V1. Keep all radio hardware disconnected.'],
 [6.8,'Radio silence stays on','Find <b>radio silence ON</b> in red. No TRAINING badge should appear on the right. Leave EMCON on.'],
 [12,'Open Station setup','Press <kbd>F8</kbd>, then <kbd>t</kbd> for <b>Practice traffic</b>.'],
 [16.1,'Check the store','Look for <b>OFF</b>. The station is using its own store.'],
 [20,'Read the question','Press <kbd>t</kbd> again. Read the question before answering.'],
 [23.5,'Enter practice','Only for <b>Enter Practice traffic?</b> press <kbd>y</kbd>. Never approve a send.'],
 [27.2,'Two clues','Look for the <b>ON</b> row and the <b>TRAINING</b> badge on the right.'],
 [33,'Check the band','The band must confirm the <b>real station</b> is in radio silence within ten seconds of entering practice. Otherwise stop.'],
 [38,'When to stop','Stop for a radio connection, an unlocked transmitter, a live queue change or real radio silence off.'],
 [41,'New message','Use <kbd>F8</kbd> to leave setup and <kbd>F2</kbd> to open a message. Keep the TRAINING badge in sight.'],
 [46,'Practice address','Enter <b>TRAIN-NCS</b> in To. Choose <b>ARS</b> if offered.'],
 [52.7,'Leave the field','Press <kbd>Tab</kbd>. Record any validation text that remains after leaving To. Stop for an unresolved error.'],
 [55.7,'Invent the details','We used <b>Practice check</b> and a single line about a green folder. Use fictitious details throughout.'],
 [60,'Check again','Confirm the <b>TRAINING</b> badge and real radio silence on the band.'],
 [63,'Once, in practice','Press <kbd>Ctrl</kbd> + <kbd>Enter</kbd> together just once. A local refusal is the expected result.'],
 [67,'Read the help line','Look for <b>“not sent: Practice traffic is on”</b>. No confirmation should open.'],
 [71.8,'Record the result','Copy the full help line with private details removed. Stop on any other result.'],
 [75,'A send question?','Press <kbd>n</kbd> to decline and stop. Never approve a send during this check.'],
 [80,'After a pass','Press <kbd>Esc</kbd> to leave the field and <kbd>Esc</kbd> again to leave the form.'],
 [84.3,'Discard this draft','Press <kbd>y</kbd> only for <b>Leave and drop what is typed?</b>'],
 [88.1,'Leave practice on','Restart the computer, sign in and reopen the local screen. Follow P7 on your practice card.'],
 [93.5,'After the restart','The right-hand badge should be gone. Verify that <b>radio silence ON</b> is still visible.'],
 [99,'Back to practice','Press <kbd>F8</kbd>, then <kbd>t</kbd>. Check <b>OFF</b>. Press <kbd>t</kbd> and confirm only <b>Enter Practice traffic?</b> with <kbd>y</kbd>.'],
 [104.5,'Check before leaving','Look for ON and the badge. The band must confirm real radio silence within ten seconds. Otherwise stop.'],
 [107,'Read it again','Press <kbd>t</kbd>. Now press <kbd>y</kbd> only for <b>Leave Practice traffic?</b>'],
 [113,'Practice is off','The row returns to <b>OFF</b>. The badge on the right disappears. The TRAINING screen name on the left can stay.'],
 [116.9,'Next on the card','Use <kbd>F8</kbd>, then <kbd>F5</kbd> to check OUTBOX for <b>P9</b>. Follow the card for P10 and the remaining checks.']
];
const stages=[
 [0,'home','P1  /  MAIN'],[13.26,'layer','P2  /  STATION SETUP'],[16.1,'off','P2  /  PRACTICE TRAFFIC'],
 [21.25,'enter','P3  /  ENTER'],[26.95,'active','P3  /  PRACTICE TRAFFIC'],
 [42.8,'operate','P4  /  MAIN'],[45.45,'form','P4  /  NEW MESSAGE'],[48.35,'typing_to','P4  /  TO'],[53.92,'addr','P4  /  VALIDATION'],
 [56.15,'typing_subject','P4  /  SUBJECT'],[57.72,'subject','P4  /  TEXT'],[58.05,'ready','P4  /  TEXT'],[60,'ready','P5  /  BEFORE THE CHECK'],
 [66.5,'result','P5  /  LOCAL REFUSAL'],[83,'field','P6  /  LEAVE FIELD'],[84.1,'discard','P6  /  DROP DRAFT'],
 [87.7,'dropped','P6  /  MAIN'],[88.95,'reboot','P7  /  RESTART'],[93.5,'restart','P7  /  AFTER CORE RESTART'],
 [99.54,'layer2','P8  /  STATION SETUP'],[100.47,'check','P8  /  PRACTICE TRAFFIC'],
 [102.76,'secondenter','P8  /  ENTER'],[104.46,'again','P8  /  CHECK THE BAND'],
 [107.72,'leave','P8  /  LEAVE'],[112.74,'ended','P8  /  PRACTICE TRAFFIC'],[117.85,'outbox','P9  /  NEXT CHECK']
];
const cards={
 reboot:['Practice card','Restart with practice still on',[
  [89,'GUIDE','Restart the <b>computer</b> and sign in.'],
  [89.65,'LOCAL SCREEN','Open <b>http://127.0.0.1:4101/</b> again.'],
  [90.5,'THIS DEMO','Only the local application core was restarted.']
 ]]
};
const radio=[2.13,650,720,440,642,424,24],off=[1.9,0,0,255,79,296,27];
const question=[1.74,0,720,10,589,221,22],yes=[1.74,0,720,424,588,213,24];
const band=[2.14,1280,0,758,30,446,22],badge=[2.25,1280,0,1011,3,96,22];
const markers={
 home:[[0,1],[6.9,...radio],[10.95,1.85,650,720,565,696,165,21]],
 layer:[[13.26,1],[13.92,1.92,650,720,572,545,184,21]],
 off:[[16.1,...off]],enter:[[21.25,...question],[25.21,...yes]],
 active:[[26.95,1.85,0,0,210,102,300,26],[29,1],[30,...badge],[32.4,1],[33.45,...band],[39.65,1]],
 operate:[[42.8,1.85,0,720,103,696,146,21]],
 form:[[45.45,1.6,0,0,211,96,576,29]],
 typing_to:[[48.35,1.6,0,0,211,96,576,29]],
 addr:[[53.92,1.6,0,0,211,96,576,29]],
 typing_subject:[[56.15,1.6,0,0,211,131,576,29]],
 subject:[[57.72,1.6,0,0,211,167,576,141]],
 ready:[[58.05,1.6,0,0,211,167,576,141],[59.5,1],[60.4,1.96,1280,0,758,3,446,49],[62.02,1],[63,1.8,0,720,10,567,156,21]],
 result:[[66.5,1.58,0,720,10,613,796,22],[67,2.32,0,720,10,613,320,22],[71.72,1.51,0,720,10,613,796,22],[80,1]],
 field:[[83,1]],discard:[[84.1,2.04,0,720,10,613,465,22]],dropped:[[87.7,1]],
 restart:[[93.5,1.93,1280,0,996,3,180,21],[95.4,1],[96.42,...radio]],
 layer2:[[99.54,1.92,650,720,572,545,184,21]],
 check:[[100.47,...off]],secondenter:[[102.76,...question]],
 again:[[104.46,1.94,1280,0,758,3,446,49]],leave:[[107.72,...question],[111.14,...yes]],
 ended:[[112.74,...off],[114.62,1],[115.6,1.36,0,0,0,3,335,20],[117.35,1]],
 outbox:[[117.85,2.1,0,0,20,173,222,22]]
};
const cues=[[13.26,'F8'],[16.1,'t',30],[21.25,'t'],[26.95,'y',48],[42.8,'F8'],[45.45,'F2',36],[53.92,'Tab',32],[57.72,'Tab',32],[66.5,'Ctrl + Enter',65,1.65],[83,'Esc'],[84.1,'Esc'],[87.7,'y'],[99.54,'F8'],[100.47,'t',31,.49],[102.76,'t'],[104.46,'y',44],[107.72,'t'],[112.74,'y',44]];
