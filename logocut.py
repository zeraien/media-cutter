import os
import argparse
from os import listdir
from os.path import isfile, join

def get_command(filename:str, start_time:str, to_time:str):
    seek = start_time and f"-ss {start_time}" or ""
    until = to_time and f"-to {to_time}" or ""
    ffmpeg_cmd = [
            "linuxserver/ffmpeg",
            f"-i '/v/{filename}'",
            seek,
            until,
            "-map 0",
            "-scodec copy",
            "-acodec copy",
            "-vcodec copy",
            f"'/v/fixed/{filename}'"
            ]
    cmd = [
            "docker",
            "run",
            "--rm",
            "-it",
            "--volume=.:/v",
            " ".join(ffmpeg_cmd)
       ]
    return cmd

def run_command(filename:str, start_time:str, to_time:str, dry_run:bool=False):
    cmd = get_command(filename=filename, start_time=start_time, to_time=to_time)
    if dry_run:
        print(" ".join(cmd))
    else:
        os.system(" ".join(cmd))

def list_files(path:str, extension:str):
    return [f for f in listdir(path) if isfile(join(path, f)) and f.endswith(extension)]

def cut_files(path:str, extension:str, start_time:str, to_time:str, dry_run:bool=False):
    files = list_files(path, extension)
    for f in files:
        run_command(f, start_time=start_time, to_time=to_time, dry_run=dry_run)

if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
            "--seek",
            "-s",
            required=False,
            type=str
            )
    parser.add_argument(
            "--until",
            "-u",
            required=False,
            type=str
            )
    parser.add_argument(
            "--dry_run",
            "--dry-run",
            action="store_true")
    _args = parser.parse_args()

    cut_files(path='.', extension='mkv', dry_run=_args.dry_run, to_time=_args.until, start_time=_args.seek)

