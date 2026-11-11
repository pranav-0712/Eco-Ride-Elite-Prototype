"""EcoRide Elite: desktop carpool prototype (CustomTkinter UI)."""

import customtkinter as ctk
from tkinter import messagebox, ttk

from ride_manager import RideError, RideManager

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Common Pune locations offered in the route dropdowns (users can also type their own)
COMMON_LOCATIONS = [
    "Kothrud", "Hinjewadi Ph 1", "Hinjewadi Ph 3", "Shivajinagar",
    "Baner", "Viman Nagar", "Pune Station", "Magarpatta City",
    "Aundh", "Katraj", "Wakad", "Pimple Saudagar", "Kharadi",
]


class EcoRideApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EcoRide Elite | Smart Carpool Prototype")
        self.geometry("1200x800")
        self.minsize(1000, 650)

        self.manager = RideManager()
        self.setup_ui()

    # ---------- UI ----------
    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar (inputs)
        self.sidebar = ctk.CTkFrame(self, width=320, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(self.sidebar, text="SMART POOL ENTRY",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)

        self.ent_name = self.create_input("Driver Name", "Jay Bhosale")
        self.ent_plate = self.create_input("Number Plate", "MH 12 XX 0000")

        # ComboBoxes allow both picking from the list and typing a custom location
        self.cb_origin = self.create_combo("Origin (Type or Select)", COMMON_LOCATIONS[0])
        self.cb_dest = self.create_combo("Destination (Type or Select)", COMMON_LOCATIONS[1])

        self.ent_time = self.create_input("Departure Time", "09:00 AM")
        self.ent_seats = self.create_input("Available Seats (1-8)", "3")

        ctk.CTkButton(self.sidebar, text="🚀 Post Ride", command=self.add_ride,
                      fg_color="#2ecc71", hover_color="#27ae60", height=45,
                      font=ctk.CTkFont(weight="bold")).pack(pady=(20, 5), padx=20)
        ctk.CTkButton(self.sidebar, text="Clear All", command=self.clear_inputs,
                      fg_color="transparent", border_width=1).pack(pady=5, padx=20)

        # Main display
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(main, text="Live Carpool Network",
                     font=ctk.CTkFont(size=26, weight="bold")).pack(anchor="w", pady=(0, 20))

        self.style_table()
        cols = ("Driver", "Vehicle No.", "From", "To", "Time", "Seats", "Status")
        # "browse" mode allows only one selected row, so actions always target one ride
        self.tree = ttk.Treeview(main, columns=cols, show="headings", selectmode="browse")
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=110)
        self.tree.pack(fill="both", expand=True)

        footer = ctk.CTkFrame(main, fg_color="transparent")
        footer.pack(fill="x", pady=15)
        ctk.CTkButton(footer, text="✅ Book Seat", command=self.book_ride,
                      fg_color="#2980b9", width=200).pack(side="left", padx=10)
        ctk.CTkButton(footer, text="🔄 Toggle Status", command=self.toggle_status,
                      fg_color="#f39c12", width=200).pack(side="left", padx=10)
        ctk.CTkButton(footer, text="🗑️ Remove Ride", command=self.delete_ride,
                      fg_color="#e74c3c", width=200).pack(side="right", padx=10)

    def style_table(self):
        """Give the ttk table a dark theme so it matches the CustomTkinter window."""
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Treeview", background="#2b2b2b", foreground="white",
                        fieldbackground="#2b2b2b", rowheight=30, borderwidth=0)
        style.map("Treeview", background=[("selected", "#1f6aa5")])
        style.configure("Treeview.Heading", background="#1f1f1f", foreground="white",
                        relief="flat", font=("Segoe UI", 11, "bold"))
        style.map("Treeview.Heading", background=[("active", "#333333")])

    def create_input(self, label, placeholder):
        ctk.CTkLabel(self.sidebar, text=label).pack(anchor="w", padx=20)
        entry = ctk.CTkEntry(self.sidebar, placeholder_text=placeholder, width=260)
        entry.pack(pady=(0, 10), padx=20)
        return entry

    def create_combo(self, label, default):
        ctk.CTkLabel(self.sidebar, text=label).pack(anchor="w", padx=20)
        combo = ctk.CTkComboBox(self.sidebar, values=COMMON_LOCATIONS, width=260)
        combo.set(default)
        combo.pack(pady=(0, 10), padx=20)
        return combo

    # ---------- Actions ----------
    def selected_index(self):
        """Return the index of the selected row, or None if nothing is selected."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("No Ride Selected", "Please select a ride from the table first.")
            return None
        return self.tree.index(selected[0])

    def add_ride(self):
        try:
            ride = self.manager.add_ride(
                driver=self.ent_name.get(), plate=self.ent_plate.get(),
                origin=self.cb_origin.get(), destination=self.cb_dest.get(),
                time=self.ent_time.get(), seats=self.ent_seats.get(),
            )
        except RideError as e:
            messagebox.showwarning(e.title, e.message)
            return
        self.refresh_table()
        messagebox.showinfo("Success", f"Carpool from {ride.origin} to {ride.destination} is now live!")

    def book_ride(self):
        idx = self.selected_index()
        if idx is None:
            return
        try:
            ride = self.manager.book_seat(idx)
        except RideError as e:
            messagebox.showwarning(e.title, e.message)
            return
        self.refresh_table(select=idx)
        extra = " That was the last seat." if ride.seats == 0 else ""
        messagebox.showinfo("Booked", f"Seat confirmed. Happy Journey!{extra}")

    def toggle_status(self):
        idx = self.selected_index()
        if idx is None:
            return
        try:
            self.manager.toggle_status(idx)
        except RideError as e:
            messagebox.showwarning(e.title, e.message)
            return
        self.refresh_table(select=idx)

    def delete_ride(self):
        idx = self.selected_index()
        if idx is None:
            return
        ride = self.manager.rides[idx]
        if messagebox.askyesno("Remove Ride", f"Remove {ride.driver}'s ride from "
                               f"{ride.origin} to {ride.destination}?"):
            self.manager.remove_ride(idx)
            self.refresh_table()

    def refresh_table(self, select=None):
        self.tree.delete(*self.tree.get_children())
        for ride in self.manager.rides:
            self.tree.insert("", "end", values=ride.as_row())
        children = self.tree.get_children()
        if select is not None and select < len(children):
            self.tree.selection_set(children[select])

    def clear_inputs(self):
        for entry in (self.ent_name, self.ent_plate, self.ent_time, self.ent_seats):
            entry.delete(0, "end")
        self.cb_origin.set(COMMON_LOCATIONS[0])
        self.cb_dest.set(COMMON_LOCATIONS[1])
        self.focus()  # move focus away so the placeholder text comes back


if __name__ == "__main__":
    app = EcoRideApp()
    app.mainloop()
