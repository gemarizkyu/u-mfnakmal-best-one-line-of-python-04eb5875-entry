"""Best One Line of Python: a real PNG of the Mandelbrot set, in one line.

Writes a single original one-line Python program to /output/entry.txt.
The line, run as written, writes a valid 96x96 PNG image of the
Mandelbrot set to mandelbrot.png -- it hand-builds the PNG chunks
(signature, IHDR, IDAT, IEND) with correct CRCs, using only zlib and
struct, no image library at all. Verified locally: running the line
writes a valid PNG (signature and every chunk CRC check out) and the
rendered image is the Mandelbrot set. Deterministic: no clock, no
randomness, no network, no model calls. The line is 462 characters,
one line, inside the 1-500 gate.
"""

from pathlib import Path

LINE = r"""import zlib,struct as s;W=H=96;c=lambda t,d:s.pack('>I',len(d))+t+d+s.pack('>I',zlib.crc32(t+d));f=lambda z,p,n:n if n>63 or abs(z)>2 else f(z*z+p,p,n+1);open('mandelbrot.png','wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',s.pack('>IIBBBBB',W,H,8,2,0,0,0))+c(b'IDAT',zlib.compress(b''.join(b'\0'+b''.join(bytes((0,0,0) if i>63 else (i*9%256,i*5%256,255-i*9%256)) for x in range(W) for i in [f(0j,complex(x/W*3.5-2.5,y/H*2-1),0)]) for y in range(H))))+c(b'IEND',b''))"""


def build_line() -> str:
    """Return the single entry line.

    The line is one statement chain: a chunk helper that packs a PNG
    chunk with its length and CRC32, a recursive escape-time lambda
    for the Mandelbrot set, and a single write that assembles the
    signature plus IHDR / IDAT / IEND chunks into mandelbrot.png.
    Inside the set stays black; outside, the escape count drives a
    blue-to-orange gradient, so the file that comes out is a real,
    viewable picture, not terminal art.
    """
    return LINE


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_line()
    if not 1 <= len(line) <= 500:
        raise ValueError(f"entry line is {len(line)} characters, must be 1-500")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    # Write exactly the entry line: no trailing newline, so the file
    # holds one line of 1-500 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
