import customtkinter as ctk
from tkinter import messagebox, ttk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ElitePoolApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EcoRide Elite | Engineering Project Prototype")
        self.geometry("1200x800")

        self.available_rides = []
        
        # Expanded list of common Pune locations
        self.common_locs = [
            "Kothrud", "Hinjewadi Ph 1", "Hinjewadi Ph 3", "Shivajinagar", 
            "Baner", "Viman Nagar", "Pune Station", "Magarpatta City", 
            "Aundh", "Katraj", "Wakad", "Pimple Saudagar", "Kharadi"
        ]

        self.setup_ui()

    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR (INPUTS) ---
        self.sidebar = ctk.CTkFrame(self, width=320, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="SMART POOL ENTRY", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)

        # Basic Info
        self.ent_name = self.create_input("Driver Name", "Jay Bhosale")
        self.ent_plate = self.create_input("Number Plate", "MH 12 XX 0000")

        # ComboBox allows BOTH selecting from list AND typing custom locations
        ctk.CTkLabel(self.sidebar, text="Origin (Type or Select)").pack(anchor="w", padx=20)
        self.cb_origin = ctk.CTkComboBox(self.sidebar, values=self.common_locs, width=260)
        self.cb_origin.pack(pady=(0, 10), padx=20)

        ctk.CTkLabel(self.sidebar, text="Destination (Type or Select)").pack(anchor="w", padx=20)
        self.cb_dest = ctk.CTkComboBox(self.sidebar, values=self.common_locs, width=260)
        self.cb_dest.pack(pady=(0, 10), padx=20)

        self.ent_time = self.create_input("Departure Time", "09:00 AM")
        self.ent_seats = self.create_input("Available Seats", "3")

        # Action Buttons
        self.btn_add = ctk.CTkButton(self.sidebar, text="🚀 Post Ride", command=self.add_ride, fg_color="#2ecc71", height=45, font=ctk.CTkFont(weight="bold"))
        self.btn_add.pack(pady=(20, 5), padx=20)
        
        self.btn_clear = ctk.CTkButton(self.sidebar, text="Clear All", command=self.clear_inputs, fg_color="transparent", border_width=1)
        self.btn_clear.pack(pady=5, padx=20)

        # --- MAIN DISPLAY ---
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(self.main_container, text="Live Carpool Network", font=ctk.CTkFont(size=26, weight="bold")).pack(anchor="w", pady=(0, 20))

        # Modern Table Setup
        cols = ("Driver", "Vehicle No.", "From", "To", "Time", "Seats", "Status")
        self.tree = ttk.Treeview(self.main_container, columns=cols, show='headings')
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=110)
        
        self.tree.pack(fill="both", expand=True)

        # Footer Actions
        self.footer = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.footer.pack(fill="x", pady=15)

        ctk.CTkButton(self.footer, text="✅ Book Seat", command=self.book_ride, fg_color="#2980b9", width=200).pack(side="left", padx=10)
        ctk.CTkButton(self.footer, text="🔄 Toggle Status", command=self.toggle_status, fg_color="#f39c12", width=200).pack(side="left", padx=10)
        ctk.CTkButton(self.footer, text="🗑️ Remove Ride", command=self.delete_ride, fg_color="#e74c3c", width=200).pack(side="right", padx=10)

    def create_input(self, label, placeholder):
        ctk.CTkLabel(self.sidebar, text=label).pack(anchor="w", padx=20)
        entry = ctk.CTkEntry(self.sidebar, placeholder_text=placeholder, width=260)
        entry.pack(pady=(0, 10), padx=20)
        return entry

    def add_ride(self):
        # Fetching data from ComboBox and Entry
        origin = self.cb_origin.get().strip()
        dest = self.cb_dest.get().strip()
        name = self.ent_name.get().strip()
        plate = self.ent_plate.get().strip()
        seats = self.ent_seats.get().strip()

        # Validation Logic
        if not all([name, plate, origin, dest, seats]):
            messagebox.showwarning("Missing Info", "All fields are required!")
            return

        if origin.lower() == dest.lower():
            messagebox.showerror("Route Error", "Origin and Destination cannot be the same place.")
            return

        if not seats.isdigit():
            messagebox.showerror("Format Error", "Seats must be a number.")
            return

        # Add to local list
        self.available_rides.append({
            "name": name, "plate": plate, "from": origin, 
            "to": dest, "time": self.ent_time.get(), 
            "seats": int(seats), "status": "Active"
        })
        self.refresh_table()
        messagebox.showinfo("Success", f"Carpool from {origin} to {dest} is now live!")

    def toggle_status(self):
        selected = self.tree.selection()
        if not selected: return
        idx = self.tree.index(selected)
        self.available_rides[idx]["status"] = "On-Hold" if self.available_rides[idx]["status"] == "Active" else "Active"
        self.refresh_table()

    def refresh_table(self):
        for item in self.tree.get_children(): self.tree.delete(item)
        for r in self.available_rides:
            self.tree.insert("", "end", values=(r["name"], r["plate"], r["from"], r["to"], r["time"], r["seats"], r["status"]))

    def book_ride(self):
        selected = self.tree.selection()
        if not selected: return
        idx = self.tree.index(selected)
        ride = self.available_rides[idx]
        if ride["status"] == "Active" and ride["seats"] > 0:
            ride["seats"] -= 1
            self.refresh_table()
            messagebox.showinfo("Booked", "Seat confirmed. Happy Journey!")
        else:
            messagebox.showwarning("Unavailable", "This ride is full or currently on hold.")

    def delete_ride(self):
        selected = self.tree.selection()
        if not selected: return
        del self.available_rides[self.tree.index(selected)]
        self.refresh_table()

    def clear_inputs(self):
        self.ent_name.delete(0, 'end')
        self.ent_plate.delete(0, 'end')
        self.ent_time.delete(0, 'end')
        self.ent_seats.delete(0, 'end')

if __name__ == "__main__":
    app = ElitePoolApp()
    app.mainloop()