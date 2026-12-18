"""Insert timed listening gaps and short synthesized taps without stretching speech."""
import math, struct, wave

def mix(path, inserts):
    with wave.open(str(path),'rb') as reader:
        fmt=reader.getparams()
        if fmt[:3] != (1,2,24000): raise ValueError('Expected mono 24kHz signed PCM16')
        voice=reader.readframes(fmt.nframes)
    data=bytearray()
    cursor=0
    gap_ms=0
    for spec in inserts:
        pos=spec['atMs']*48
        length=spec['durationMs']
        gap_ms+=length
        if not (cursor<pos<len(voice) and 0<length<=8000 and gap_ms<=15000):
            raise ValueError('Invalid listening gap')
        data.extend(voice[cursor:pos])
        silence=bytearray(length*48)
        for start in spec.get('ticks',[]):
            if not 0<=start<=length-80: raise ValueError('Tap outside gap')
            for n in range(1920):
                t=n/24000
                amplitude=4200*math.exp(-66*t)*min(1,t*500)
                tap=math.sin(2*math.pi*(860*t-1600*t*t))
                struct.pack_into('<h',silence,start*48+n*2,round(amplitude*tap))
        data.extend(silence)
        cursor=pos
    data.extend(voice[cursor:])
    with wave.open(str(path),'wb') as writer:
        writer.setparams(fmt)
        writer.writeframes(data)
