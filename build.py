# Downloads the PRIC 2027 app files from Google Drive and unpacks them into "public".
import io, os, urllib.request, zipfile
FILE_ID = "1TUgGBuEyAROfX-ppa_GOY3WRIit4jU77"
url = "https://drive.usercontent.google.com/download?id=" + FILE_ID + "&export=download&confirm=t"
data = urllib.request.urlopen(url, timeout=60).read()
assert data[:2] == b"PK", "Download did not return a zip file. Check that the Drive file is shared with anyone with the link."
os.makedirs("public", exist_ok=True)
zipfile.ZipFile(io.BytesIO(data)).extractall("public")
print("Unpacked", len(os.listdir("public")), "items into public/")
