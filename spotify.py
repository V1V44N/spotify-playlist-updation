import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import os

load_dotenv()
client_id=os.getenv("client_id")
client_secret=os.getenv("client_secret")

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id,
                                            client_secret=client_secret,
                                            redirect_uri="http://127.0.0.1:1234/",
                                            scope="user-library-read playlist-read-private playlist-read-collaborative playlist-modify-private playlist-modify-public"))
print(sp.me()["display_name"])
'''taylor_uri = 'spotify:artist:06HL4z0CvFAxyc27GXpf02'
results = sp.artist_albums(taylor_uri, album_type='album', limit='10')
albums = results['items']
while results['next']:
    results = sp.next(results)
    albums.extend(results['items'])

for album in albums:
    print(album['name'])'''
# for k,v in sp.me().items():
#     print(k ,"\t" ,v) 
vivaan_uri='spotify:user:312mzpdsijbbxaucrjmo3h5s2ste'


def playlists():
    res=sp.current_user_playlists(limit=10)
    print(res.keys())
    print(res['total'])

    for i in res["items"]:
        print(len(i), i["name"])
def liked(): #my liked tracks
    l=[]
    c=0
    while True:
        try:
            o= 50*c
            tr= sp.current_user_saved_tracks(limit=50, offset=o)
            if tr["items"]==[]:
                print("break1")
                break
            for i in tr["items"]:
                l.append(i["track"]["uri"])
                # print(l[-1])
                # print(o,c)
            c+=1
            #tr=sp.next(tr)
        except:
            print("break")
            break
    return l

def ilike(): #tracks in the public playlist
    k=[]
    c=0
    while True:
        try:
            o=50*c
            res=sp.playlist_items("3m7CUMs2scBRKaLYtIdpth",additional_types=["track"], limit=50, offset=o)
            if res["items"]==[]:
                print("break1.1")
                break
            for i in res["items"]:
                k.append(i["item"]["uri"])
                # print(k[-1])
                # print(o,c)
            c+=1
        except:
            print("break.1")
            break
    return k
l=liked()
k=ilike()
print(len(l), len(k), len(l) -len(k)) 
'''
for i in l:
    if i in k:                #this keeps the songs not in public playlist
        l.pop(i)                # might be wrong
print(len(l))
'''

j=[]
d={}
for i in k:
    d[i]=k.count(i)
for a,b in d.items():
    if b>1:
        sp.playlist_remove_all_occurrences_of_items(playlist_id="3m7CUMs2scBRKaLYtIdpth",items=[b])
        print(a,b)
for a,b in d.items():
    print(a,":",b)

# for i in range(29):
#     ik=j[10*i: 10 + 10*i]
#     sp.playlist_add_items(playlist_id="3m7CUMs2scBRKaLYtIdpth",items=ik)

