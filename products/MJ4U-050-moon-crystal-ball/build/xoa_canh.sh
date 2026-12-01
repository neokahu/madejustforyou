#!/bin/bash
# Erase the reference engraving from one Trending Custom scene with Nano Banana Pro (kie.ai, 2K, ~$0.09).
# usage: xoa_canh.sh <ref.jpg> <out.png> "<scene words kept, e.g. the woman, the hands, the sofa>"
set -e
K=$(grep '^KIE_AI_API_KEY=' ~/.global-keys.env | cut -d= -f2- | tr -d "\"'")
U=$(curl -s -X POST "https://kieai.redpandaai.co/api/file-stream-upload" -H "Authorization: Bearer $K" -F "file=@$1" --form-string "uploadPath=mj4u/050" | /usr/local/bin/python3 -c "import json,sys;print(json.load(sys.stdin)['data']['downloadUrl'])")
export KIE_API_KEY=$K
P="Use Image 1 as the scene. Make the inside of the crystal ball clear, empty glass glowing with the same warm light from the base, with no text, no moon and no engraving inside. Keep $3, the wooden base, the lighting, and the ball size, position and glass highlights exactly as in Image 1."
IN=$(/usr/local/bin/python3 -c 'import json,sys;print(json.dumps(dict(prompt=sys.argv[1],image_input=[sys.argv[2]],aspect_ratio="1:1",resolution="2K",output_format="png")))' "$P" "$U")
R=$(node ~/.agents/skills/kie-models/scripts/kie-cli.mjs run nano-banana-pro --max-credits 40 --input "$IN" 2>&1)
URL=$(echo "$R" | grep -o 'https://tempfile.aiquickdraw[^"]*png' | head -1)
[ -z "$URL" ] && { echo "FAIL $1: $R" | tail -5; exit 1; }
curl -s -o "$2" "$URL"
ID=$(basename "$URL" .png)
cd ~/Desktop/projects/worktree/madejustforyou/product-research
/usr/local/bin/python3 -c "
import csv,datetime,os,sys
f=sys.argv[1]; f=f[f.index('products/'):]
csv.writer(open('marketing/facebook-ads/media-cost-ledger.csv','a',newline='')).writerow([datetime.datetime.now().isoformat(timespec='seconds'),'','MJ4U-050','','','050-listing-'+os.path.basename(f)[:2]+'-erase','listing image scene: erase reference engraving','image','kie.ai','nano-banana-pro',sys.argv[2],'charged',0.09,'','','',2048,2048,'','',os.path.getsize(sys.argv[1]),f,'kept','scene '+os.path.basename(sys.argv[3]),1,'1:1 2K png',sys.argv[4]])" "$(cd - >/dev/null; realpath "$2")" "$ID" "$1" "$P"
echo "OK $2 $ID"
