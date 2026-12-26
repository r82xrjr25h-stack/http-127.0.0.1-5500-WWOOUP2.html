import sys,os,re,json,time,torch,soundfile as sf
K=sys.argv[1]; seed=int(sys.argv[2]); idx=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
P=re.search(r'^P="(.*)"',open(K+'/gen.py').read(),re.M).group(1)
L=[re.sub(r'\s*\|\s*',' ',l.strip()) for l in open('script_my.txt') if l.strip()]; W=json.load(open('windows.json'))
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained(K+'/model',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate
for i in (idx or range(len(L))):
    o=f'vo/{i:02d}_s{seed}.wav'
    if os.path.exists(o): continue
    torch.manual_seed(seed); t=time.time()
    w=m.generate(text=L[i],prompt_wav_path=K+'/ref.wav',prompt_text=P,reference_wav_path=K+'/ref.wav',cfg_value=2.0,inference_timesteps=10,max_len=400,retry_badcase=False)
    sf.write(o,w,sr); print('LINE',i,'dur %.2f window %.2f took %.0f'%(len(w)/sr,W[i][1]-W[i][0],time.time()-t),flush=True)
print('DONE')
