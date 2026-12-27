for n in "$@"; do node ../../tools/seek_render.mjs versions/panel/$n.html --size 1080x1920 --at 5.6,8.5,14.3,18.1,20.8,36 --dir versions/work/tmp/ps_$n > /dev/null & done; wait
