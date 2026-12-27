import torch,soundfile as sf,sys,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4)
_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
m=C.from_pretrained(device=torch.device('cpu'));print('charge',flush=True)
P=["Vos amis arrivent dans cinq minutes.","Alors, écoutez-moi bien.","Le jambon ? Vous le planquez.","Le chorizo ? Vous le planquez aussi.","L'huile d'olive ? Planquée !","Et vous sortez... les chips.","Ça vient d'Andalousie, et ça ne se partage pas."]
for n,ref in(('s','k.wav'),('d',None)):
    for i,t in enumerate(P):
        z=time.time();torch.manual_seed(7+i);k={'audio_prompt_path':ref} if ref else {}
        w=m.generate(t,language_id='fr',exaggeration=.6,cfg_weight=.4 if ref else .3,**k);sf.write(f'cb/{n}{i}.wav',w[0].numpy(),m.sr);print(n,i,round(w.shape[1]/m.sr,2),round(time.time()-z),flush=True)
    if n=='s': torch.manual_seed(3);w=m.generate("Los Jiménez.",language_id='es',audio_prompt_path='k.wav');sf.write('cb/s7.wav',w[0].numpy(),m.sr)
torch.manual_seed(3);w=m.generate("Los Jiménez.",language_id='es');sf.write('cb/d7.wav',w[0].numpy(),m.sr);print('FINI')
