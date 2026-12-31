from pathlib import Path
subs=[
(.7,4.35,"Can you practice handling radio messages\nwithout a radio?"),
(4.94,6.56,"Meet mARScom."),
(6.95,10.10,"It brings the modem, automatic link setup,"),
(10.1,12.49,"and message handling for an HF radio station"),
(12.49,14.9,"together on one Linux computer."),
(16.45,19.39,"For this independent GhostNet preview,"),
(20.46,24.17,"we’re using a spare computer\nwith no radio attached."),
(24.82,26.21,"See that red line?"),
(26.36,29.71,"Radio silence is on. We leave it on."),
(29.98,32.65,"Now, let’s open Station setup"),
(32.76,35.41,"and choose Practice traffic."),
(39.68,41.88,"The training badge tells us"),
(41.93,44.36,"we’re working in a separate copy."),
(44.7,46.51,"And the band confirms"),
(46.60,50.24,"the real station is still in radio silence."),
(50.62,53.15,"Let’s write a message to the practice station."),
(53.33,54.75,"Just a few words."),
(54.92,56.98,"The blue lantern is ready."),
(58.08,59.4,"In practice,"),
(59.45,62.39,"I press Control and Enter together."),
(62.61,64.96,"There it is. Not sent."),
(65.23,66.86,"Practice traffic is on."),
(66.93,68.29,"That’s the check."),
(69.32,71.5,"The message stays off the air."),
(71.73,74.54,"If your screen differs, stop there."),
(74.65,78.59,"Tell us what you saw in your private report.")
]
markers=[(0,'First look'),(4.75,'The station'),(15.85,'No radio'),(29.90,'Practice copy'),(50.4,'New message'),(57.7,'Local check'),(71.65,'Your report'),(81,'End')]
def ts(n,sep):
 ms=round(n*1000)
 return '00:%02d:%02d%s%03d'%(ms//60000,ms//1000%60,sep,ms%1000)
def subs_file(sep):
 return ''.join(f'{i+1}\n{ts(a,sep)} --> {ts(b,sep)}\n{s}\n\n' for i,(a,b,s) in enumerate(subs)).rstrip()+"\n"
Path('english.srt').write_text(subs_file(','))
Path('review/english.vtt').write_text('WEBVTT\n\n'+subs_file('.'))
Path('marker.txt').write_text(';FFMETADATA1\ntitle=Meet mARScom\ncomment=Independent technical preview. Candidate 11. Internal review only. No radio connected.\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a*1000)}\nEND={round(b*1000)}\ntitle={s}\n' for (a,s),(b,_) in zip(markers,markers[1:])))
