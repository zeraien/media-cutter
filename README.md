Cut away studio logos and split files that contain multiple episodes.
This is a very early work in progress but it basically goes through all files in the current dir
and writes outputs in the "fixed" dir.
The outputs will have the same names and the inputs but cut.
You can, for now, either specify to cut the file until a specific time `-s 10` will cut the first 10 seconds.
Or `-u 00:20:00` which will save the first 20 minutes of the file and remove the rest.
Subtitles are preserved and properly cut as well.
