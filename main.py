"""
Option B: Upload file to file.io and generate a QR code of the returned URL
Install: pip install requests qrcode[pillow]
Usage: python upload_and_qr.py path/to/file.xlsx output_qr.png
"""
import sys, requests, qrcode

UPLOAD_ENDPOINT = ""  # public, ephemeral-file host — change if you have a corporate host

def upload_and_make_qr(input_path, out_png):
    files = {'file': open(input_path, 'rb')}
    print("Uploading...")
    r = requests.post(UPLOAD_ENDPOINT, files=files)
    if r.status_code != 200:
        raise RuntimeError(f"Upload failed: {r.status_code} {r.text}")
    resp = r.json()
    # file.io returns {'success': True, 'key':'...', 'link':'https://file.io/<id>'}
    url = resp.get("link") or resp.get("url") or resp.get("data") or None
    if not url:
        print("Response JSON:", resp)
        raise RuntimeError("Could not find URL in upload response.")
    print("Uploaded. URL:", url)

    qr = qrcode.make(url)
    qr.save(out_png)
    print(f"Saved QR image to {out_png}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python upload_and_qr.py <input.xlsx> <output_qr.png>")
        sys.exit(1)
    upload_and_make_qr(sys.argv[1], sys.argv[2])
