import os
import tkinter as tk
from PIL import Image, ImageTk
import bk2

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
ICON_PATH = os.path.join(BASE_FOLDER, "icon.png")
TECHNIQUE_IMAGE_FOLDER = os.path.join(BASE_FOLDER, "technique_images")

technique_images = {
    "Arm Triangle Choke": "arm-triangle-roger-gracie.jpg",
    "Armbar": "armbar.webp",
    "Gogoplata": "gogoplata.jpg",
    "Americana": "americana.jpg",
    "Kimura": "kimura.jpg",
    "Heel Hook": "heel-hook.jpg",
    "Rear Naked Choke": "rear-naked-choke.jpg",
    "Guillotine": "guillotine.jpg",
    "Triangle Choke": "triangle-choke.jpg",
    "Omoplata": "omoplata.webp",
    "Double Leg": "double-leg.png",
    "Single Leg": "single-leg.jpg",
    "Osoto Gari": "osoto-gari.jpg",
    "Ouchi Gari": "ouchi-gari.webp",
    "Body Lock Takedown": "body-lock-takedown.jpg",
    "Scissor Sweep": "scissor-sweep.avif",
    "Butterfly Sweep": "butterfly-sweep.jpg",
    "Flower Sweep": "flower-sweep.png",
    "Balloon Sweep": "balloon-sweep.jpg",
    "Arm Drag Sweep": "arm-drag.jpg",
    "Pendulum Sweep": "pendulum-sweep.jpg",
    "Hip Bump Sweep": "hip-bump-sweep.png",
    "X-Guard Sweep": "x-guard-sweep.webp",
    "De La Riva Sweep": "de-la-riva.jpg",
    "Tripod Sweep": "tripod-sweep.jpg",
}

app = tk.Tk()
icon_image = None
current_technique_image = None

try:
    icon_image = tk.PhotoImage(file=ICON_PATH)
    app.iconphoto(False, icon_image)
except Exception:
    icon_image = None

app.title("BJJ TRAINING")

window_width = 1200
window_height = 1300

screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

if window_width > screen_width - 80:
    window_width = screen_width - 80

if window_height > screen_height - 120:
    window_height = screen_height - 120

app.geometry(f"{window_width}x{window_height}")
app.resizable(False, False)
app.configure(bg="#000000")

current_mode = "category"
current_category = "submission"
details_open = False

search_text = tk.StringVar()


def clear_content():
    global current_technique_image
    for i in content_frame.winfo_children():
        i.destroy()
    current_technique_image = None


def update_scroll_region(event=None):
    content_canvas.configure(scrollregion=content_canvas.bbox("all"))


def update_content_width(event):
    content_canvas.itemconfig(content_window, width=event.width)


def on_mouse_wheel(event):
    if content_frame.winfo_reqheight() > content_canvas.winfo_height():
        content_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


def on_mouse_wheel_up(event):
    if content_frame.winfo_reqheight() > content_canvas.winfo_height():
        content_canvas.yview_scroll(-1, "units")


def on_mouse_wheel_down(event):
    if content_frame.winfo_reqheight() > content_canvas.winfo_height():
        content_canvas.yview_scroll(1, "units")


def show_local_technique_image(technique):
    global current_technique_image

    technique_name = technique["name"]

    if technique_name not in technique_images:
        return

    image_path = os.path.join(TECHNIQUE_IMAGE_FOLDER, technique_images[technique_name])

    if not os.path.exists(image_path):
        return

    try:
        image = Image.open(image_path)
        image.thumbnail((620, 360), Image.LANCZOS)
        current_technique_image = ImageTk.PhotoImage(image)

        image_label = tk.Label(
            content_frame,
            image=current_technique_image,
            bg="#000000",
            bd=0,
        )
        image_label.pack(pady=(12, 18))
    except Exception:
        current_technique_image = None


def show_top_bar():
    if not top_bar.winfo_manager():
        top_bar.pack(fill="x", padx=20, pady=(0, 12), before=content_area)




def hide_top_bar():
    if top_bar.winfo_manager():
        top_bar.pack_forget()


def update_menu_buttons():
    if current_mode == "category" and current_category == "submission" and search_text.get().strip() == "":
        submission_button.config(bg="#ff4d4d", fg="white")
    else:
        submission_button.config(bg="#111111", fg="#ff4d4d")


    if current_mode == "category" and current_category == "takedown" and search_text.get().strip() == "":
        takedown_button.config(bg="#ff9f1a", fg="white")
    else:
        takedown_button.config(bg="#111111", fg="#ff9f1a")



    if current_mode == "category" and current_category == "sweep" and search_text.get().strip() == "":
        sweep_button.config(bg="#42a5f5", fg="white")
    else:
        sweep_button.config(bg="#111111", fg="#42a5f5")


def show_empty_message(message):
    empty_label = tk.Label(
        content_frame,
        text=message,
        fg="#888888",
        bg="#000000",
        font=("Arial", 13),
    )
    empty_label.pack(pady=40)


def create_technique_card(technique, category_key):
    category_color = "#42a5f5"
    category_text = "Sweep"

    if category_key == "submission":
        category_color = "#ff4d4d"
        category_text = "Submission"

    if category_key == "takedown":
        category_color = "#ff9f1a"
        category_text = "Takedown"

    if category_key == "sweep":
        category_color = "#42a5f5"
        category_text = "Sweep"

    card = tk.Frame(content_frame, bg="#161616", bd=0)
    card.pack(fill="x", padx=20, pady=10)

    left_color = tk.Frame(card, bg=category_color, width=6)
    left_color.pack(side="left", fill="y")

    inside = tk.Frame(card, bg="#161616")
    inside.pack(fill="both", expand=True, padx=10, pady=10)

    name_label = tk.Label(
        inside,
        text=technique["name"],
        fg="white",
        bg="#161616",
        font=("Arial", 14, "bold"),
    )
    name_label.pack(anchor="w")

    tag_label = tk.Label(
        inside,
        text=category_text,
        bg="#232323",
        fg="#d6d6d6",
        font=("Arial", 9),
        padx=8,
        pady=3,
    )
    tag_label.pack(anchor="w", pady=5)

    def open_detail(event):
        show_detail(technique, category_key)

    card.bind("<Button-1>", open_detail)
    left_color.bind("<Button-1>", open_detail)
    inside.bind("<Button-1>", open_detail)
    name_label.bind("<Button-1>", open_detail)
    tag_label.bind("<Button-1>", open_detail)


def refresh_content(*args):
    global details_open

    if details_open:
        return

    clear_content()
    show_top_bar()
    content_canvas.yview_moveto(0)

    query = search_text.get().strip()
    techniques_to_show = []
    section_title = ""
    empty_message = ""

    if query != "":
        techniques_to_show = bk2.search_techniques(query)
        section_title = f'Результаты поиска: "{query}"'
        empty_message = "Ничего не найдено"
    else:
        if current_mode == "study":
            section_title = "Моё изучение"
            empty_message = "Пока ничего не добавлено"

            study_items = bk2.get_study()
            for technique in study_items:
                category_key = bk2.get_category_by_id(technique["id"])
                if category_key:
                    techniques_to_show.append((technique, category_key))
        else:
            if current_category == "submission":
                section_title = "Submission"
            if current_category == "takedown":
                section_title = "Takedown"
            if current_category == "sweep":
                section_title = "Sweep"

            empty_message = "Приёмов пока нет"
            all_techniques = bk2.get_all_techniques(current_category)

            for technique in all_techniques:
                techniques_to_show.append((technique, current_category))

    header_label = tk.Label(
        content_frame,
        text=section_title,
        fg="white",
        bg="#000000",
        font=("Arial", 16, "bold"),
    )
    header_label.pack(anchor="w", padx=20, pady=(5, 10))

    if len(techniques_to_show) == 0:
        show_empty_message(empty_message)
    else:
        for item in techniques_to_show:
            technique = item[0]
            category_key = item[1]
            create_technique_card(technique, category_key)

    update_menu_buttons()


def show_category_list(category_key):
    global current_mode
    global current_category
    global details_open

    current_mode = "category"
    current_category = category_key
    details_open = False

    if search_text.get().strip() != "":
        search_text.set("")
    else:
        refresh_content()


def show_study_list():
    global current_mode
    global details_open

    current_mode = "study"
    details_open = False

    if search_text.get().strip() != "":
        search_text.set("")
    else:
        refresh_content()


def back_to_current_view():
    global details_open
    details_open = False
    refresh_content()


def show_detail(technique, category_key):
    global details_open

    details_open = True
    clear_content()
    hide_top_bar()
    content_canvas.yview_moveto(0)

    category_text = "Sweep"

    if category_key == "submission":
        category_text = "Submission"

    if category_key == "takedown":
        category_text = "Takedown"

    if category_key == "sweep":
        category_text = "Sweep"

    name_label = tk.Label(
        content_frame,
        text=technique["name"],
        fg="white",
        bg="#000000",
        font=("Arial", 20, "bold"),
    )
    name_label.pack(pady=20)

    tag_label = tk.Label(
        content_frame,
        text=category_text,
        bg="#2a2a2a",
        fg="#cccccc",
        font=("Arial", 10),
        padx=10,
        pady=3,
    )
    tag_label.pack()

    show_local_technique_image(technique)

    description_label = tk.Label(
        content_frame,
        text=technique["description"],
        fg="#bbbbbb",
        bg="#000000",
        wraplength=700,
        justify="left",
        font=("Arial", 11),
    )
    description_label.pack(pady=20)

    status_label = tk.Label(
        content_frame,
        text="",
        fg="#74c69d",
        bg="#000000",
        font=("Arial", 10, "bold"),
    )
    status_label.pack(pady=(0, 8))

    opened_from_study = False
    if current_mode == "study" and search_text.get().strip() == "":
        opened_from_study = True

    if opened_from_study:
        def remove_current_technique():
            result = bk2.remove_from_study(technique["id"])
            if result == "Удалено":
                back_to_current_view()
            else:
                status_label.config(text=result)

        remove_button = tk.Button(
            content_frame,
            text="Удалить из моего изучения",
            command=remove_current_technique,
            bg="#c23b3b",
            fg="white",
            activebackground="#d9534f",
            relief="flat",
            padx=20,
            pady=10,
            font=("Arial", 10, "bold"),
        )
        remove_button.pack(pady=5)
    else:
        def add_current_technique():
            result = bk2.add_to_study(technique["id"])
            status_label.config(text=result)

        add_button = tk.Button(
            content_frame,
            text="Добавить в моё изучение",
            command=add_current_technique,
            bg="#2E8BFF",
            fg="white",
            activebackground="#55a3ff",
            relief="flat",
            padx=20,
            pady=10,
            font=("Arial", 10, "bold"),
        )
        add_button.pack(pady=5)

    video_button = tk.Button(
        content_frame,
        text="Открыть видео",
        command=lambda: bk2.open_video(technique["id"]),
        bg="#1f1f1f",
        fg="white",
        activebackground="#303030",
        relief="flat",
        padx=20,
        pady=10,
    )
    video_button.pack(pady=5)

    back_button = tk.Button(
        content_frame,
        text="Назад",
        command=back_to_current_view,
        bg="#111111",
        fg="white",
        activebackground="#222222",
        relief="flat",
        padx=20,
        pady=8,
    )
    back_button.pack(pady=20)


def on_submission_enter(event):
    if not (current_mode == "category" and current_category == "submission" and search_text.get().strip() == ""):
        submission_button.config(bg="#ff4d4d", fg="white")


def on_submission_leave(event):
    if not (current_mode == "category" and current_category == "submission" and search_text.get().strip() == ""):
        submission_button.config(bg="#111111", fg="#ff4d4d")


def on_takedown_enter(event):
    if not (current_mode == "category" and current_category == "takedown" and search_text.get().strip() == ""):
        takedown_button.config(bg="#ff9f1a", fg="white")


def on_takedown_leave(event):
    if not (current_mode == "category" and current_category == "takedown" and search_text.get().strip() == ""):
        takedown_button.config(bg="#111111", fg="#ff9f1a")


def on_sweep_enter(event):
    if not (current_mode == "category" and current_category == "sweep" and search_text.get().strip() == ""):
        sweep_button.config(bg="#42a5f5", fg="white")


def on_sweep_leave(event):
    if not (current_mode == "category" and current_category == "sweep" and search_text.get().strip() == ""):
        sweep_button.config(bg="#111111", fg="#42a5f5")


title_label = tk.Label(
    app,
    text="BJJ TRAINING",
    font=("Arial", 26, "bold"),
    fg="white",
    bg="#000000",
)
title_label.pack(pady=15)

top_bar = tk.Frame(app, bg="#000000")

search_label = tk.Label(
    top_bar,
    text="Поиск приёмов",
    fg="#bbbbbb",
    bg="#000000",
    font=("Arial", 10, "bold"),
)
search_label.pack(side="left", padx=(0, 10))

search_entry = tk.Entry(
    top_bar,
    textvariable=search_text,
    bg="#181818",
    fg="white",
    insertbackground="white",
    relief="flat",
    font=("Arial", 12),
    width=40,
)
search_entry.pack(side="left", fill="x", expand=True, ipady=8)

study_button = tk.Button(
    top_bar,
    text="Моё изучение",
    command=show_study_list,
    bg="#1c1c1c",
    fg="white",
    activebackground="#2E8BFF",
    relief="flat",
    bd=0,
    padx=18,
    pady=10,
    font=("Arial", 10, "bold"),
)
study_button.pack(side="left", padx=(12, 0))

content_area = tk.Frame(app, bg="#000000")
content_area.pack(fill="both", expand=True)

content_canvas = tk.Canvas(
    content_area,
    bg="#000000",
    highlightthickness=0,
    bd=0,
)
content_canvas.pack(fill="both", expand=True)

content_frame = tk.Frame(content_canvas, bg="#000000")
content_window = content_canvas.create_window((0, 0), window=content_frame, anchor="nw")

content_frame.bind("<Configure>", update_scroll_region)
content_canvas.bind("<Configure>", update_content_width)

app.bind_all("<MouseWheel>", on_mouse_wheel)
app.bind_all("<Button-4>", on_mouse_wheel_up)
app.bind_all("<Button-5>", on_mouse_wheel_down)

menu_frame = tk.Frame(app, bg="#000000")
menu_frame.pack(pady=10)

submission_frame = tk.Frame(menu_frame, bg="#ff4d4d")
submission_frame.pack(side="left", padx=10)

submission_button = tk.Button(
    submission_frame,
    text="Submissions",
    command=lambda: show_category_list("submission"),
    bg="#111111",
    fg="#ff4d4d",
    activebackground="#ff4d4d",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=22,
    pady=12,
    cursor="hand2",
    font=("Arial", 10, "bold"),
)
submission_button.pack(padx=1, pady=1)
submission_button.bind("<Enter>", on_submission_enter)
submission_button.bind("<Leave>", on_submission_leave)

takedown_frame = tk.Frame(menu_frame, bg="#ff9f1a")
takedown_frame.pack(side="left", padx=10)

takedown_button = tk.Button(
    takedown_frame,
    text="Takedowns",
    command=lambda: show_category_list("takedown"),
    bg="#111111",
    fg="#ff9f1a",
    activebackground="#ff9f1a",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=22,
    pady=12,
    cursor="hand2",
    font=("Arial", 10, "bold"),
)
takedown_button.pack(padx=1, pady=1)
takedown_button.bind("<Enter>", on_takedown_enter)
takedown_button.bind("<Leave>", on_takedown_leave)

sweep_frame = tk.Frame(menu_frame, bg="#42a5f5")
sweep_frame.pack(side="left", padx=10)

sweep_button = tk.Button(
    sweep_frame,
    text="Sweeps",
    command=lambda: show_category_list("sweep"),
    bg="#111111",
    fg="#42a5f5",
    activebackground="#42a5f5",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=22,
    pady=12,
    cursor="hand2",
    font=("Arial", 10, "bold"),
)
sweep_button.pack(padx=1, pady=1)
sweep_button.bind("<Enter>", on_sweep_enter)
sweep_button.bind("<Leave>", on_sweep_leave)

search_text.trace_add("write", refresh_content)

show_top_bar()
show_category_list("submission")

app.mainloop()
