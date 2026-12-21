"""Sinh icon PWA 192/512 PNG bằng thư viện chuẩn (không cần file nhị phân trong repo)."""
import pathlib, struct, zlib
RGB=(245,158,11)
def png(size):
    raw=b"".join(b"\x00"+bytes(RGB)*size for _ in range(size))
    def chunk(t,d):
        c=t+d; return struct.pack(">I",len(d))+c+struct.pack(">I",zlib.crc32(c)&0xffffffff)
    return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",size,size,8,2,0,0,0))
            +chunk(b"IDAT",zlib.compress(raw))+chunk(b"IEND",b""))
if __name__=="__main__":
    web=pathlib.Path(__file__).resolve().parent.parent/"web"
    for s in (192,512): (web/f"icon-{s}.png").write_bytes(png(s))
    print("icons ok")
