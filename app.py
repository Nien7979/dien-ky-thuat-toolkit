"""Ứng dụng desktop (Windows/macOS) — GUI tkinter, dùng lõi src.dien."""
import tkinter as tk
from tkinter import messagebox
from src.dien import motor_current, voltage_drop, select_mccb, capacitor_kvar

FIELDS=[("kw","Công suất động cơ (kW)","15"),("v","Điện áp (V)","380"),("ph","Số pha (1/3)","3"),
("a","Dòng tải (A)","40"),("m","Chiều dài dây (m)","50"),("mm2","Tiết diện dây đồng (mm²)","10"),
("pf","cosφ hiện tại","0.8")]
def main():
    root=tk.Tk(); root.title("Điện Kỹ Thuật Toolkit"); root.geometry("460x620")
    entries={}
    for key,label,default in FIELDS:
        tk.Label(root,text=label,anchor="w").pack(fill="x",padx=16,pady=(10,0))
        e=tk.Entry(root); e.insert(0,default); e.pack(fill="x",padx=16); entries[key]=e
    out=tk.Text(root,height=9); out.pack(fill="both",expand=True,padx=16,pady=12)
    def calc():
        try:
            g=lambda k: float(entries[k].get())
            drop=voltage_drop(g("a"),g("m"),g("mm2"),phases=int(g("ph")),voltage_v=g("v"))
            text=(f"Dòng động cơ: {motor_current(g('kw'),g('v'),int(g('ph')))} A\n"
                  f"Sụt áp: {drop['drop_v']} V ({drop['drop_percent']}%) — {'đạt' if drop['dat_chuan_5pct'] else 'VƯỢT'} chuẩn 5%\n"
                  f"MCCB đề xuất: {select_mccb(g('a'))['mccb_a']} A\n"
                  f"Tụ bù lên cosφ 0,95: {capacitor_kvar(g('kw'),g('pf'))} kVAr\n\n"
                  "Kết quả tham khảo, thi công thật phải đối chiếu tiêu chuẩn hiện hành.")
        except Exception as e:
            messagebox.showerror("Lỗi nhập liệu",str(e)); return
        out.delete("1.0","end"); out.insert("end",text)
    tk.Button(root,text="Tính",command=calc,height=2).pack(fill="x",padx=16,pady=(0,16))
    calc(); root.mainloop()
if __name__=="__main__": main()
