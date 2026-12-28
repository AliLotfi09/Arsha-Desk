#!/usr/bin/env python3
import os,shutil,subprocess,sys
import gi
gi.require_version("Gtk","4.0")
from gi.repository import Gtk,GLib,Gdk
CSS="""window{background:#e9e2d6;color:#292724}.header{background:#292724;padding:18px}.brand{font-size:22px;font-weight:800;letter-spacing:3px;color:#eee6d9}.eyebrow{color:#c08b70;font-size:10px;letter-spacing:2px}.card{background:#f3eee5;border:1px solid #d5c9b8;border-radius:18px;padding:20px}.title{font-size:25px;font-weight:750;color:#292724}.entry{background:#faf7f1;color:#292724;border:1px solid #cfc2b0;border-radius:10px;padding:12px}button.primary{background:#873d35;color:#fff8ef;border-radius:11px;padding:11px 18px;font-weight:700}button.primary:hover{background:#a65345}.status{color:#873d35;font-weight:700}"""
def find_engine():
 p=os.environ.get("ASHA_ENGINE") or shutil.which("blooddesk")
 if p and os.path.isfile(p) and os.access(p,os.X_OK):return os.path.abspath(p)
 p=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","build","blooddesk"))
 return p if os.path.isfile(p) and os.access(p,os.X_OK) else None
class Win(Gtk.ApplicationWindow):
 def __init__(self,app):
  super().__init__(application=app,title="ASHA Desk");self.set_default_size(720,580);self.bin=find_engine();self.host=None
  root=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=18);self.set_child(root)
  h=Gtk.Box(spacing=12);h.add_css_class("header")
  for s,c in [("𐎠","brand"),("ASHA DESK","brand"),("REMOTE CONNECTION · DESKTOP","eyebrow")]:
   l=Gtk.Label(label=s);l.add_css_class(c);h.append(l)
  h.append(Gtk.Box(hexpand=True));self.state=Gtk.Label(label="● READY");self.state.add_css_class("eyebrow");h.append(self.state);root.append(h)
  b=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=18);b.set_margin_top(18);b.set_margin_start(32);b.set_margin_end(32);root.append(b)
  for s,c in [("THE DIGITAL GATEWAY","eyebrow"),("Your devices, connected.","title"),("Start a session or connect to another workstation.","")]:
   l=Gtk.Label(label=s,xalign=0);l.add_css_class(c) if c else None;b.append(l)
  share=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=12);share.add_css_class("card")
  l=Gtk.Label(label="Share this device",xalign=0);l.add_css_class("title");share.append(l)
  self.hostbtn=Gtk.Button(label="Start sharing");self.hostbtn.add_css_class("primary");self.hostbtn.connect("clicked",self.toggle);share.append(self.hostbtn);b.append(share)
  conn=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=12);conn.add_css_class("card")
  l=Gtk.Label(label="Connect to a device",xalign=0);l.add_css_class("title");conn.append(l)
  self.remote=Gtk.Entry();self.remote.set_placeholder_text("000 000 000");self.remote.add_css_class("entry");conn.append(self.remote)
  row=Gtk.Box(spacing=10);self.server=Gtk.Entry();self.server.set_text("127.0.0.1:21116");self.server.set_hexpand(True);self.server.add_css_class("entry");row.append(self.server)
  self.connbtn=Gtk.Button(label="Connect");self.connbtn.add_css_class("primary");self.connbtn.connect("clicked",self.connect_peer);row.append(self.connbtn);conn.append(row);b.append(conn)
  self.msg=Gtk.Label(label="Ready when you are.",xalign=0);self.msg.add_css_class("status");b.append(self.msg)
  css=Gtk.CssProvider();css.load_from_data(CSS.encode());Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(),css,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
  if not self.bin:self.msg.set_text("Install BloodDesk engine or set ASHA_ENGINE.");self.hostbtn.set_sensitive(False);self.connbtn.set_sensitive(False)
 def toggle(self,_):
  if self.host and self.host.poll() is None:self.host.terminate();self.host=None;self.hostbtn.set_label("Start sharing");self.state.set_text("● READY");return
  try:self.host=subprocess.Popen([self.bin,"host","--fps","60"],start_new_session=True);self.hostbtn.set_label("Stop sharing");self.state.set_text("● SHARING");GLib.timeout_add(1000,self.poll)
  except Exception as e:self.msg.set_text(str(e))
 def poll(self):
  if not self.host or self.host.poll() is not None:self.host=None;self.hostbtn.set_label("Start sharing");self.state.set_text("● READY");return False
  return True
 def connect_peer(self,_):
  ident=self.remote.get_text().strip()
  if not ident:self.msg.set_text("Enter a device ID.");return
  cmd=[self.bin,"connect","--id",ident];srv=self.server.get_text().strip()
  if srv:cmd += ["--server",srv]
  try:subprocess.Popen(cmd,start_new_session=True);self.msg.set_text("Rendezvous lookup started.")
  except Exception as e:self.msg.set_text(str(e))
 def do_close_request(self):
  if self.host and self.host.poll() is None:self.host.terminate()
  return False
class App(Gtk.Application):
 def __init__(self):super().__init__(application_id="io.asha.Desk")
 def do_activate(self):
  w=self.props.active_window or Win(self);w.present()
if __name__=="__main__":raise SystemExit(App().run(sys.argv))
