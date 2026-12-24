# Start, voice, spoken line
lines = [
 (1.1,'Mara',"If you’re crossing Northspan Bridge tonight... turn around."),
 (5.1,'Mara',"I know how that sounds."),
 (9,'Mara',"This is Mara Velez. Port Cale Radio."),
 (12.4,'Mara',"Eleven forty-seven. Our last night on the air."),
 (16.3,'Mara',"Goodnight, Dad."),
 (21,'Mara',"Line three?"),
 (23.4,'Mara',"You're not even plugged in."),
 (26.1,'Radio',"This is an emergency broadcast. Port Cale, eleven fifty-nine P.M."),
 (32.1,'Radio',"Northspan Bridge has collapsed. Multiple vehicles are in the water."),
 (37.4,'Mara',"Eleven fifty-nine?"),
 (40,'Mara',"That's twelve minutes from now."),
 (44,'Mara',"Come on, Eli. Pick up."),
 (47,'Elias',"You finally call and that's your hello?"),
 (50,'Mara',"Get off the bridge. Now!"),
 (52.5,'Elias',"I'm halfway across. What's going on?"),
 (56,'Mara',"Pull over. Do you see a red light?"),
 (59.4,'Elias',"Yeah. There's a phone here. An old one."),
 (64,'Radio',"The first car went over at the emergency phone."),
 (68,'Elias',"Mara? Why can I hear you on the radio?"),
 (72,'Mara',"That's me."),
 (74,'Elias',"It's ringing."),
 (76,'Mara',"Eli, listen to me!"),
 (81,'Mara',"Eli?"),
 (86,'Radio',"Whatever happens... don't let Elias answer."),
 (90.35,'Elias',"Hello?")
]
if __name__ == '__main__':
    import soundfile as sf
    from kokoro_onnx import Kokoro
    import onnxruntime as rt
    from pathlib import Path
    options=rt.SessionOptions()
    options.intra_op_num_threads=3
    session=rt.InferenceSession('work/cast.onnx',options,providers=['CPUExecutionProvider'])
    engine=Kokoro.from_session(session,'work/voices.bin')
    for i,(t,who,line) in enumerate(lines):
        if Path(f'work/v{i}.wav').exists(): continue
        wav,sr=engine.create(line,voice='am_michael' if who=='Elias' else 'af_heart',speed=.94 if who=='Radio' else 1,lang='en-us')
        sf.write(f'work/v{i}.wav',wav,sr)
        print(i,len(wav)/sr,flush=True)
