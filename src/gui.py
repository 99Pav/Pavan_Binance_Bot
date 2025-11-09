#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import logging, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from market_orders import place_market_order
from limit_orders import place_limit_order

logging.basicConfig(filename=os.path.join(os.path.dirname(__file__), "..", "bot.log"),
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

COMMON_SYMBOLS=["BTCUSDT","ETHUSDT","BNBUSDT","XRPUSDT","SOLUSDT","ADAUSDT"]

def log_output(msg):
    ts=datetime.datetime.now().strftime("[%H:%M:%S] ")
    txt_output.insert(tk.END, ts+msg+"\n")
    txt_output.see(tk.END)

def validate_inputs(symbol, side, qty, price=None, limit=False):
    if not symbol or not symbol.endswith("USDT"):
        messagebox.showerror("Invalid Symbol","Symbol must end with 'USDT' (e.g., BTCUSDT).")
        return False
    if side not in ["BUY","SELL"]:
        messagebox.showerror("Invalid Side","Please select BUY or SELL.")
        return False
    try:
        qty=float(qty)
        if qty<=0: raise ValueError
    except:
        messagebox.showerror("Invalid Quantity","Quantity must be a positive number.")
        return False
    if limit:
        try:
            price=float(price)
            if price<=0: raise ValueError
        except:
            messagebox.showerror("Invalid Price","Price must be a positive number.")
            return False
    return True

def place_market():
    symbol=combo_symbol.get().strip().upper()
    side=combo_side.get().strip().upper()
    qty=entry_qty.get().strip()
    dry=var_dry.get()
    if not validate_inputs(symbol,side,qty): return
    try:
        res=place_market_order(symbol,side,float(qty),dry_run=dry)
        log_output(f"Market order result: {res}")
    except Exception as e:
        log_output(f"Error: {e}")

def place_limit():
    symbol=combo_symbol.get().strip().upper()
    side=combo_side.get().strip().upper()
    qty=entry_qty.get().strip()
    price=entry_price.get().strip()
    dry=var_dry.get()
    if not validate_inputs(symbol,side,qty,price,limit=True): return
    try:
        res=place_limit_order(symbol,side,float(qty),float(price),dry_run=dry)
        log_output(f"Limit order result: {res}")
    except Exception as e:
        log_output(f"Error: {e}")

root=tk.Tk()
root.title("Binance Bot GUI (Offline, Validation)")
root.geometry("600x440")

frame=ttk.Frame(root,padding=10)
frame.pack(fill=tk.BOTH,expand=True)

ttk.Label(frame,text="Symbol").grid(row=0,column=0,sticky="w")
combo_symbol=ttk.Combobox(frame,values=COMMON_SYMBOLS)
combo_symbol.grid(row=0,column=1,sticky="ew",padx=5,pady=2)
combo_symbol.set("BTCUSDT")

ttk.Label(frame,text="Side").grid(row=1,column=0,sticky="w")
combo_side=ttk.Combobox(frame,values=["BUY","SELL"],state="readonly")
combo_side.grid(row=1,column=1,sticky="ew",padx=5,pady=2)
combo_side.set("BUY")

ttk.Label(frame,text="Quantity").grid(row=2,column=0,sticky="w")
entry_qty=ttk.Entry(frame)
entry_qty.grid(row=2,column=1,sticky="ew",padx=5,pady=2)
entry_qty.insert(0,"0.001")

ttk.Label(frame,text="Price (limit only)").grid(row=3,column=0,sticky="w")
entry_price=ttk.Entry(frame)
entry_price.grid(row=3,column=1,sticky="ew",padx=5,pady=2)
entry_price.insert(0,"60000")

var_dry=tk.BooleanVar(value=True)
chk_dry=ttk.Checkbutton(frame,text="Dry-run (no real orders)",variable=var_dry)
chk_dry.grid(row=4,column=0,columnspan=2,sticky="w",pady=6)

btn_market=ttk.Button(frame,text="Place Market Order",command=place_market)
btn_market.grid(row=5,column=0,sticky="ew",padx=2,pady=4)
btn_limit=ttk.Button(frame,text="Place Limit Order",command=place_limit)
btn_limit.grid(row=5,column=1,sticky="ew",padx=2,pady=4)

ttk.Label(frame,text="Output").grid(row=6,column=0,sticky="w",pady=(8,0))
txt_output=scrolledtext.ScrolledText(frame,height=10)
txt_output.grid(row=7,column=0,columnspan=2,sticky="nsew",pady=4)

frame.columnconfigure(1,weight=1)
frame.rowconfigure(7,weight=1)

root.mainloop()
