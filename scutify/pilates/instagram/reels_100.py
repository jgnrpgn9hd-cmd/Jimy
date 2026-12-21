# Monte les 10 reels de gen_100 : accroche 3 s, trois gestes 3,6 s, fin 2 s, fondus et léger zoom. Muets.
import os, subprocess, glob
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'rendu100')
for b in sorted({os.path.basename(f).rsplit('_', 1)[0] for f in glob.glob(os.path.join(R, 'c*_reel_*_0.jpg'))}):
    imgs = [f'{b}_0.jpg', f'{b}_1.jpg', f'{b}_2.jpg', f'{b}_3.jpg', 'fin.jpg']; durs = [3.0, 3.6, 3.6, 3.6, 2.2]; X = .4
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for i, d in zip(imgs, durs): cmd += ['-framerate', '30', '-loop', '1', '-t', str(d), '-i', os.path.join(R, i)]
    fc = ''.join(f"[{k}]scale=1188:2112,zoompan=z='1+0.04*on/{int(d*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1[v{k}];" for k, d in enumerate(durs))
    last, off = 'v0', durs[0] - X
    for k in range(1, 5):
        fc += f"[{last}][v{k}]xfade=transition=fade:duration={X}:offset={off:.2f}[x{k}];"; last = f'x{k}'; off += durs[k] - X
    cmd += ['-filter_complex', fc.rstrip(';'), '-map', f'[{last}]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-movflags', '+faststart', os.path.join(R, b + '.mp4')]
    subprocess.run(cmd, check=True)
    subprocess.run(['cp', os.path.join(R, b + '_0.jpg'), os.path.join(R, b + '_couverture.jpg')])
    print(b)
