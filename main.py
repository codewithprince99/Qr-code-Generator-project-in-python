import tkinter as tk
from tkinter import filedialog, messagebox

try:
    import qrcode
    from PIL import Image, ImageTk
except ImportError as e:
    missing = str(e).split(' ')[-1].replace("'", "")
    raise SystemExit(
        f"Missing dependency: {missing}. Install with: pip install qrcode[pil] pillow"
    )


def generate_qr(data: str, file_path: str, size: int = 10, border: int = 4):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')
    img.save(file_path)
    return img


def on_generate():
    data = entry_data.get().strip()
    if not data:
        messagebox.showwarning('Validation', 'Please enter text/URL to encode as QR code.')
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension='.png',
        filetypes=[('PNG Files', '*.png'), ('All Files', '*.*')],
        title='Save QR code as',
    )

    if not save_path:
        return

    try:
        img = generate_qr(data, save_path)
        messagebox.showinfo('Success', f'QR code saved to:\n{save_path}')
        show_preview(img)
    except Exception as exc:
        messagebox.showerror('Error', f'Failed to generate QR code:\n{exc}')


def show_preview(img: Image.Image):
    preview_size = 250
    preview_img = img.copy().resize((preview_size, preview_size), Image.LANCZOS)
    tk_img = ImageTk.PhotoImage(preview_img)

    label_preview.configure(image=tk_img)
    label_preview.image = tk_img


root = tk.Tk()
root.title('QR Code Generator')
root.geometry('480x420')
root.resizable(False, False)

frame = tk.Frame(root, padx=16, pady=16)
frame.pack(fill='both', expand=True)

label_title = tk.Label(frame, text='QR Code Generator', font=('Segoe UI', 18, 'bold'))
label_title.pack(pady=(0, 12))

label_data = tk.Label(frame, text='Text / URL to encode:', font=('Segoe UI', 11))
label_data.pack(anchor='w')

entry_data = tk.Entry(frame, font=('Segoe UI', 11), width=46)
entry_data.pack(pady=(4, 12), padx=2)

button_generate = tk.Button(frame, text='Generate & Save QR', font=('Segoe UI', 11, 'bold'), bg='#4caf50', fg='white', padx=10, pady=6, command=on_generate)
button_generate.pack(pady=(0, 14))

label_preview_title = tk.Label(frame, text='Preview:', font=('Segoe UI', 11, 'bold'))
label_preview_title.pack(anchor='w')

label_preview = tk.Label(frame, bd=1, relief='solid', width=250, height=250)
label_preview.pack(pady=(6, 0))

root.mainloop()