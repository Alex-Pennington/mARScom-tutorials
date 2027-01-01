set -e
ffmpeg -v error -y -i picture.mp4 -i narration.wav -i english.srt -f ffmetadata -i marker.txt -map_metadata 3 -map_chapters 3 -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -b:a 160k -ar 48000 -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:a:0 language=eng -disposition:s:0 0 -movflags +faststart review/Meet-mARScom.mp4
ffmpeg -v error -y -ss 1 -i review/Meet-mARScom.mp4 -frames:v 1 -q:v 2 review/poster.jpg
