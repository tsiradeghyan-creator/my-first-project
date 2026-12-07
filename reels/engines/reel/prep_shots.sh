#!/bin/bash
# Reel 2 v2 footage: YouTube (Blokada trailer, Bekorner teaser, Mi gexecik or anons) + Ani's Instagram
set -e
Y=/home/claude/footage3/yt; A=/home/claude/footage3/ani; O=/home/claude/reel2/shots
GR="eq=contrast=1.10:saturation=0.86:brightness=-0.015,curves=master='0/0.03 0.25/0.21 0.75/0.80 1/0.97'"
band() { # src start dur out [speed] [crop_y]
  sp=${5:-1}; cy=${6:-0}
  ffmpeg -v error -y -ss $2 -t $3 -i $1 -an -vf "setpts=${sp}*PTS,fps=30,crop=1280:536:0:${cy},scale=1080:452:flags=lanczos,$GR" -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/$4.mp4
}
band $Y/blokada_trailer.mp4 68.45 2.6 bl_red 1.55 0
band $Y/blokada_trailer.mp4 89.0 6.0 bl_ovation 1.0 20
band $Y/bekorner_teaser.mp4 49.0 3.0 bk_soldiers 1.0 40
band $Y/bekorner_teaser.mp4 9.6 3.0 bk_door 1.0 40
band $Y/blokada_trailer.mp4 72.4 3.0 bl_table 1.0 0
# phone screen 520x920 from Mi gexecik or (centre crop)
ffmpeg -v error -y -ss 14.4 -t 2.4 -i $Y/migexecikor_anons85.mp4 -an -vf "fps=30,crop=405:720:560:0,scale=520:920:flags=lanczos,$GR" -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/mgo_phone.mp4
ffmpeg -v error -y -ss 42.3 -t 3.0 -i $Y/migexecikor_anons85.mp4 -an -vf "fps=30,crop=405:720:438:0,scale=520:920:flags=lanczos" -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/mgo_poster.mp4
# Ani: typewriter close-up (vertical source) -> 1000x522 card
ffmpeg -v error -y -ss 8.05 -t 3.0 -i $A/DerkMbhOUAs.mp4 -an -vf "fps=30,crop=720:376:0:330,scale=1000:522:flags=lanczos,$GR" -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/ani_typewriter.mp4
ls -la $O
