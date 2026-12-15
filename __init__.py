import speech_recognition as sr
import os

#path = "C:/Users/caioc/Desktop/Spotify - Atalho.lnk"
#os.system(f"open {path}")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print("Microphone with name \"{1}\" found for `Microphone(device_index={0})`".format(index, name))
