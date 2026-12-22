import sys,base64,time,subprocess
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.on('console',lambda m:print(m.text) if 'GPU stall' not in m.text else None); g.on('pageerror',lambda e:print(e)); g.set_default_timeout(120000); g.goto('file:///tmp/demo/i.html'); g.wait_for_function('window.ready')
    J="t=>{draw(t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)}"
    if sys.argv[1]=='png':
        for t in sys.argv[2:]:
            s=time.time(); open(f'f{t}.jpg','wb').write(base64.b64decode(g.evaluate(J,float(t)).split(',')[1])); print(t,round(time.time()-s,2))
    else:
        a,z=int(sys.argv[2]),int(sys.argv[3]); f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z): f.stdin.write(base64.b64decode(g.evaluate(J,i/30).split(',')[1]))
        f.stdin.close(); f.wait()
