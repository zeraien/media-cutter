# What

Cut away studio logos and split files that contain multiple episodes.

# Why
You know how your kids cartoons always have more than one episode in the same file, well, frell that.
Also, I'm tired of the Netflix logo AND the studio logos in my kids cartoons, so I'm cutting that away.

# Huh

This is a very early work in progress but it basically goes through all files in the current dir
and writes outputs in the "fixed" dir.
The outputs will have the same names and the inputs but cut.
You can, for now, either specify to cut the file until a specific time `-s 10` will cut the first 10 seconds.
Or `-u 00:20:00` which will save the first 20 minutes of the file and remove the rest.
Subtitles are preserved and properly cut as well.
