import sys
import subprocess
import tempfile
import requests
import customtkinter as ctk
from tkinter import messagebox, Toplevel
import json
import os
import time
import threading
import random
from datetime import datetime, timedelta
import math

URL = "https://raw.githubusercontent.com/minhdayhjhj/ttcfacebook/refs/heads/main/ttcfacebook.py"
TDS_URL = "https://raw.githubusercontent.com/minhdayhjhj/ch-n-qu-ae-i-tao-b-ngu/refs/heads/main/doimktds.py"
GOLIKE_URL = "https://raw.githubusercontent.com/minhdayhjhj/greklghfdkljgdjsdkfgjsl/refs/heads/main/AutoTheads.py"
GOLIKE_IG_URL = "https://raw.githubusercontent.com/minhdayhjhj/t-ibij-i-n/refs/heads/main/golikeig.py"
GOLIKE_IG_V1_URL = "https://raw.githubusercontent.com/minhdayhjhj/thtrehrhtrhrhr/refs/heads/main/golikeigv1.py"
GOLIKE_IG_V2_URL = "https://raw.githubusercontent.com/minhdayhjhj/legendary-octo-system/refs/heads/main/igv2_pro.py"
DVMXH_URL = "https://raw.githubusercontent.com/minhdayhjhj/KhangDevxcod/refs/heads/main/DVMXH.py"
GOLIKE_TIKTOK_URL = "https://raw.githubusercontent.com/minhdayhjhj/r-threkgrekal/refs/heads/main/goliketiktok.py"
GOLIKE_TWITTER_URL = "https://raw.githubusercontent.com/minhdayhjhj/5yhrthtdrhd/refs/heads/main/Goliketwitter.py"
GOLIKE_YOUTUBE_URL = "https://raw.githubusercontent.com/minhdayhjhj/literate-memory/refs/heads/main/golikeytb_pro_max_ultra.py"
GOLIKE_LINKEDIN_URL = "https://raw.githubusercontent.com/minhdayhjhj/ghthstr/refs/heads/main/Linkedin.py"
CREATE_MAIL_URL = "https://raw.githubusercontent.com/minhdayhjhj/rgretss/refs/heads/main/gop.py"
FB_GOI_YOU_KET_BAN_URL = "https://raw.githubusercontent.com/minhdayhjhj/khanguchudf/refs/heads/main/fbgoiyketban.py"
FB_TUONG_TAC_CHEO_URL = "https://raw.githubusercontent.com/minhdayhjhj/solid-disco/refs/heads/main/1.py"
SHARE_AO_TOKEN_URL = "https://raw.githubusercontent.com/minhdayhjhj/trtr/refs/heads/main/shareaotoken.py"

# New: Check proxy live/die script
CHECK_PROXY_URL = "https://raw.githubusercontent.com/minhdayhjhj/1-1-1/refs/heads/main/checklivedie.py"

# New: Đào Proxy (New) script
DAOPROXY_URL = "https://raw.githubusercontent.com/minhdayhjhj/jubilant-disco/refs/heads/main/daoproxy.py"

# New: TDS Instagram (New) script
TDS_INSTAGRAM_URL = "https://raw.githubusercontent.com/minhdayhjhj/special-guacamole/refs/heads/main/tdsig_pro_ultra.py"

# New: TDS TikTok script
TDS_TIKTOK_URL = "https://raw.githubusercontent.com/minhdayhjhj/shiny-guacamole/refs/heads/main/tdstiktok_ultra_pro_max.py"

# New: TDS TikTokNow feature
TIKTOKNOW_URL = "https://raw.githubusercontent.com/minhdayhjhj/upgraded-fortnight/refs/heads/main/tiktoknow.py"

# Set appearance and theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class ModernCard(ctk.CTkFrame):
    """Custom modern card widget with hover effects"""
    def __init__(self, parent, width=280, height=120, **kwargs):
        super().__init__(parent, width=width, height=height, **kwargs)
        self.configure(
            corner_radius=20,
            border_width=2,
            border_color=("#e2e8f0", "#374151"),
            fg_color=("#f8fafc", "#111827")
        )
        self.original_fg = self.cget("fg_color")
        self.original_border = self.cget("border_color")
        
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
    
    def on_enter(self, event):
        self.configure(
            border_color=("#3b82f6", "#3b82f6"),
            fg_color=("#f1f5f9", "#374151")
        )
    
    def on_leave(self, event):
        self.configure(
            border_color=self.original_border,
            fg_color=self.original_fg
        )

class AnimatedButton(ctk.CTkButton):
    """Custom animated button with pulse effect"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.pulse_active = False
        self.pulse_count = 0
        
    def start_pulse(self):
        if not self.pulse_active:
            self.pulse_active = True
            self.pulse_count = 0
            self.pulse_animation()
    
    def stop_pulse(self):
        self.pulse_active = False
        self.configure(fg_color=self.original_fg)
    
    def pulse_animation(self):
        if self.pulse_active:
            self.pulse_count += 1
            if self.pulse_count % 4 == 0:
                # Bright pulse
                self.configure(fg_color=self.bright_color)
            elif self.pulse_count % 4 == 2:
                # Normal color
                self.configure(fg_color=self.normal_color)
            
            self.after(300, self.pulse_animation)

class UltraApp(ctk.CTk):
    def __init__(self, user_key=None):
        super().__init__()
        self.user_key = user_key
        self.title("⚡ ULTRA TOOL GỘP PRO - KHANGDEVX EDITION")
        self.geometry("1400x900")
        self.minsize(1200, 800)
        self.resizable(True, True)
        
        # Configure grid
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Custom colors
        self.primary_color = ("#3b82f6", "#1e40af")
        self.secondary_color = ("#10b981", "#059669")
        self.accent_color = ("#f59e0b", "#d97706")
        self.danger_color = ("#ef4444", "#dc2626")
        self.purple_color = ("#8b5cf6", "#7c3aed")
        self.pink_color = ("#ec4899", "#be185d")
        self.cyan_color = ("#06b6d4", "#0891b2")
        
        self.create_ultra_interface()
        self.update_time()
        self.check_sleep_reminder()
        
    def create_ultra_interface(self):
        # Main container with beautiful background
        self.main_container = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=("#f8fafc", "#0f172a")
        )
        self.main_container.grid(row=0, column=0, sticky="nsew")
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)
        
        # Content frame with glass morphism effect
        self.content_frame = ctk.CTkFrame(
            self.main_container,
            corner_radius=25,
            border_width=3,
            border_color=("#e2e8f0", "#4b5563"),
            fg_color=("#ffffff", "#1e293b"),
        )
        self.content_frame.grid(row=0, column=0, padx=30, pady=30, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)
        
        # Scrollable content
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self.content_frame,
            corner_radius=20,
            fg_color="transparent"
        )
        self.scrollable_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.scrollable_frame.grid_rowconfigure(0, weight=1)
        self.scrollable_frame.grid_columnconfigure(0, weight=1)
        
        self.create_ultra_header()
        self.create_category_tabs()
        self.create_tool_sections()
        self.create_status_section()
        
    def create_ultra_header(self):
        """Create ultra-beautiful header"""
        header_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=25,
            height=120,
            fg_color=("#dbeafe", "#1e3a8a"),
            border_width=2,
            border_color=("#3b82f6", "#3b82f6")
        )
        header_frame.grid(row=0, column=0, padx=20, pady=(20, 25), sticky="ew")
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Logo and branding
        logo_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        logo_frame.grid(row=0, column=0, padx=30, pady=20, sticky="nsw")
        
        # Main title with beautiful effect
        title_label = ctk.CTkLabel(
            logo_frame,
            text="⚡ ULTRA TOOL GỘP",
            font=ctk.CTkFont(family="Segoe UI", size=48, weight="bold"),
            text_color=("#3b82f6", "#60a5fa"),
        )
        title_label.pack(anchor="w")
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            logo_frame,
            text="🔥 KHANGDEVX PRO EDITION - UNLIMITED POWER 🔥",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=("#f59e0b", "#fbbf24"),
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))
        
        # Right side - Time and status
        right_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        right_frame.grid(row=0, column=2, padx=30, pady=20, sticky="nse")
        
        self.time_label = ctk.CTkLabel(
            right_frame,
            text="",
            font=ctk.CTkFont(family="Consolas", size=16, weight="bold"),
            text_color=("#10b981", "#34d399")
        )
        self.time_label.pack(anchor="e")
        
        self.greeting_label = ctk.CTkLabel(
            right_frame,
            text="",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color=("#06b6d4", "#22d3ee")
        )
        self.greeting_label.pack(anchor="e", pady=(5, 0))
        
        # Description
        desc_label = ctk.CTkLabel(
            self.scrollable_frame,
            text="🚀 Bộ công cụ tổng hợp tiện ích mạnh mẽ - Phiên bản Ultra Pro với giao diện hiện đại",
            font=ctk.CTkFont(family="Segoe UI", size=16),
            text_color=("#64748b", "#94a3b8")
        )
        desc_label.grid(row=1, column=0, padx=20, pady=(0, 25), sticky="ew")
        
    def create_category_tabs(self):
        """Create beautiful category tabs"""
        self.tab_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=20,
            height=60,
            fg_color=("#1e293b", "#1e293b"),
            border_width=1,
            border_color=("#3b82f6", "#3b82f6")
        )
        self.tab_frame.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="ew")
        self.tab_frame.grid_columnconfigure((0,1,2,3,4,5), weight=1)
        
        # Tab buttons
        self.tabs = {}
        tab_names = [
            ("🎵 TikTok", "tiktok"),
            ("📸 Instagram", "instagram"),
            ("💙 Facebook", "facebook"),
            ("📺 YouTube & More", "other"),
            ("🛠️ Tiện Ích", "utility"),
            ("🔧 Proxy", "proxy")
        ]
        
        for i, (name, key) in enumerate(tab_names):
            btn = ctk.CTkButton(
                self.tab_frame,
                text=name,
                width=150,
                height=40,
                corner_radius=15,
                font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
                fg_color=("#3b82f6", "#1e40af"),
                hover_color=("#60a5fa", "#2563eb"),
                border_width=2,
                border_color=("#3b82f6", "#2563eb"),
                command=lambda k=key: self.switch_tab(k)
            )
            btn.grid(row=0, column=i, padx=5, pady=10, sticky="ew")
            self.tabs[key] = btn
        
        # Activate first tab
        self.activate_tab("tiktok")
        
    def switch_tab(self, tab_name):
        """Switch between tabs"""
        self.active_tab = tab_name
        
        # Update tab appearance
        for key, btn in self.tabs.items():
            if key == tab_name:
                btn.configure(
                    fg_color=("#3b82f6", "#1e40af"),
                    border_color=("#3b82f6", "#3b82f6")
                )
            else:
                btn.configure(
                    fg_color=("#3b82f6", "#1e40af"),
                    border_color=("#60a5fa", "#2563eb")
                )
        
        # Show/hide sections
        for key in self.tool_sections:
            if key == tab_name:
                self.tool_sections[key].grid()
            else:
                self.tool_sections[key].grid_remove()
    
    def activate_tab(self, tab_name):
        """Initialize tab activation"""
        self.active_tab = tab_name
        for key, btn in self.tabs.items():
            if key == tab_name:
                btn.configure(
                    fg_color=("#3b82f6", "#1e40af"),
                    border_color=("#3b82f6", "#3b82f6")
                )
    
    def create_tool_sections(self):
        """Create organized tool sections"""
        self.tool_sections = {}
        
        # TIKTOK SECTION
        tiktok_frame = self.create_category_section("🎵 CÔNG CỤ TIKTOK", "tiktok_tools")
        self.tool_sections["tiktok"] = tiktok_frame
        
        tiktok_tools = [
            ("💎 TTC FACEBOOK V2", URL, self.primary_color, "⭐"),
            ("🎵 TDS TIKTOK", TDS_TIKTOK_URL, self.danger_color, "🆕"),
            ("🎵 GOLIKE TIKTOK", GOLIKE_TIKTOK_URL, self.cyan_color, "🔥"),
            ("🎵 TDS TIKTOKNOW", TIKTOKNOW_URL, self.pink_color, "🆕")
        ]
        
        self.create_tool_cards(tiktok_frame, tiktok_tools, 4)
        
        # INSTAGRAM SECTION
        instagram_frame = self.create_category_section("📸 CÔNG CỤ INSTAGRAM", "instagram_tools")
        self.tool_sections["instagram"] = instagram_frame
        
        instagram_tools = [
            ("📸 GOLIKE INSTAGRAM", GOLIKE_IG_URL, self.pink_color, "🔥"),
            ("📱 GOLIKE INSTAGRAM V1", GOLIKE_IG_V1_URL, self.accent_color, "⚡"),
            ("🆕 GOLIKE INSTAGRAM V2", GOLIKE_IG_V2_URL, self.cyan_color, "🚀"),
            ("📸 TDS INSTAGRAM", TDS_INSTAGRAM_URL, self.danger_color, "🆕")
        ]
        
        self.create_tool_cards(instagram_frame, instagram_tools, 4)
        
        # FACEBOOK SECTION
        facebook_frame = self.create_category_section("💙 CÔNG CỤ FACEBOOK", "facebook_tools")
        self.tool_sections["facebook"] = facebook_frame
        
        facebook_tools = [
            ("💎 TƯƠNG TÁC CHÉO FACEBOOK", FB_TUONG_TAC_CHEO_URL, self.secondary_color, "💎"),
            ("👥 GỢI Ý KẾT BẠN FACEBOOK", FB_GOI_YOU_KET_BAN_URL, self.primary_color, "👥")
        ]
        
        self.create_tool_cards(facebook_frame, facebook_tools, 2)
        
        # OTHER SOCIAL MEDIA SECTION
        other_frame = self.create_category_section("📺 YOUTUBE & MẠNG XÃ HỘI KHÁC", "other_tools")
        self.tool_sections["other"] = other_frame
        
        other_tools = [
            ("▶️ GOLIKE YOUTUBE", GOLIKE_YOUTUBE_URL, ("#ff0000", "#cc0000"), "📺"),
            ("🐦 GOLIKE TWITTER", GOLIKE_TWITTER_URL, ("#1da1f2", "#0a56b3"), "🐦"),
            ("💼 GOLIKE LINKEDIN", GOLIKE_LINKEDIN_URL, ("#0077b5", "#005582"), "💼"),
            ("💬 GOLIKE AUTO THREADS", GOLIKE_URL, self.secondary_color, "💬")
        ]
        
        self.create_tool_cards(other_frame, other_tools, 4)
        
        # UTILITY SECTION
        utility_frame = self.create_category_section("🛠️ CÔNG CỤ TIỆN ÍCH", "utility_tools")
        self.tool_sections["utility"] = utility_frame
        
        utility_tools = [
            ("🔐 ĐỔI MẬT KHẨU TDS", TDS_URL, self.purple_color, "🔐"),
            ("🛒 DỊCH VỤ MẠNG XÃ HỘI", DVMXH_URL, self.secondary_color, "🛒"),
            ("📧 TẠO MAIL", CREATE_MAIL_URL, self.primary_color, "📧"),
            ("🔑 SHARE ẢO TOKEN", SHARE_AO_TOKEN_URL, self.accent_color, "🔑")
        ]
        
        self.create_tool_cards(utility_frame, utility_tools, 4)
        
        # PROXY SECTION
        proxy_frame = self.create_category_section("🔧 CÔNG CỤ PROXY", "proxy_tools")
        self.tool_sections["proxy"] = proxy_frame
        
        proxy_tools = [
            ("🔎 CHECK PROXY SỐNG/CHẾT", CHECK_PROXY_URL, self.cyan_color, "🔍"),
            ("⛏️ ĐÀO PROXY", DAOPROXY_URL, self.purple_color, "⛏️")
        ]
        
        self.create_tool_cards(proxy_frame, proxy_tools, 2)
        
        # Show TikTok section by default
        self.tool_sections["tiktok"].grid()
        
    def create_category_section(self, title, section_id):
        """Create a category section with title and card layout"""
        section_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )
        
        # Section title with beautiful effect
        title_label = ctk.CTkLabel(
            section_frame,
            text=title,
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color=("#3b82f6", "#60a5fa"),
        )
        title_label.pack(pady=(0, 20), anchor="w")
        
        # Cards container
        cards_frame = ctk.CTkFrame(
            section_frame,
            fg_color="transparent"
        )
        cards_frame.pack(fill="x", padx=10)
        
        return section_frame
        
    def create_tool_cards(self, parent, tools, columns):
        """Create tool cards in a grid layout"""
        cards_frame = parent.winfo_children()[-1]  # Get the cards frame
        
        for i, (name, url, color, badge) in enumerate(tools):
            row = i // columns
            col = i % columns
            
            card = ModernCard(cards_frame, width=320, height=140)
            card.grid(row=row, column=col, padx=15, pady=15, sticky="ew")
            cards_frame.grid_columnconfigure(col, weight=1)
            
            # Card content
            card_content = ctk.CTkFrame(card, fg_color="transparent")
            card_content.pack(fill="both", expand=True, padx=15, pady=15)
            
            # Badge
            if badge:
                badge_label = ctk.CTkLabel(
                    card_content,
                    text=badge,
                    font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
                    text_color=("#ffffff", "#ffffff"),
                    fg_color=color,
                    corner_radius=12,
                    width=30,
                    height=20
                )
                badge_label.pack(anchor="ne", padx=(0, 0), pady=(0, 5))
            
            # Tool name
            name_label = ctk.CTkLabel(
                card_content,
                text=name,
                font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
                text_color=("#1e293b", "#f1f5f9"),
                wraplength=280
            )
            name_label.pack(anchor="w", pady=(5, 10))
            
            # Launch button
            launch_btn = ctk.CTkButton(
                card_content,
                text="🚀 KHỞI CHẠY",
                height=35,
                corner_radius=10,
                font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
                fg_color=color,
                hover_color=color,
                border_width=2,
                border_color=("#ffffff", "#e2e8f0"),
                command=lambda u=url: self.start_fetch(u)
            )
            launch_btn.pack(fill="x", pady=(5, 0))
    
    def create_status_section(self):
        """Create beautiful status section"""
        status_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=20,
            height=80,
            fg_color=("#1e293b", "#1e293b"),
            border_width=1,
            border_color=("#3b82f6", "#3b82f6")
        )
        status_frame.grid(row=10, column=0, padx=20, pady=(30, 20), sticky="ew")
        status_frame.grid_columnconfigure(1, weight=1)
        
        # Progress bar
        self.progress = ctk.CTkProgressBar(
            status_frame,
            height=8,
            corner_radius=4,
            progress_color=("#10b981", "#34d399"),
            fg_color=("#374151", "#374151"),
        )
        self.progress.grid(row=0, column=0, columnspan=3, padx=30, pady=(15, 5), sticky="ew")
        self.progress.set(0)
        
        # Status text
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="✨ Sẵn sàng sử dụng - Ultra Mode Activated",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color=("#10b981", "#34d399")
        )
        self.status_label.grid(row=1, column=0, columnspan=3, padx=30, pady=(0, 15))
        
        # Exit button
        exit_btn = ctk.CTkButton(
            status_frame,
            text="❌ THOÁT ULTRA MODE",
            height=40,
            corner_radius=12,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            fg_color=("#ef4444", "#dc2626"),
            hover_color=("#dc2626", "#b91c1c"),
            border_width=2,
            border_color=("#ef4444", "#f87171"),
            command=self.destroy
        )
        exit_btn.grid(row=1, column=2, padx=(0, 30), pady=(0, 15), sticky="e")
    
    def set_loading(self, loading: bool, message: str = ""):
        """Enhanced loading state with beautiful animations"""
        if loading:
            self.progress.configure(mode="indeterminate")
            self.progress.start()
            self.status_label.configure(
                text_color=("#f59e0b", "#fbbf24"),
                text=f"⏳ {message}"
            )
            self.status_label.after(100, self.start_pulse_animation)
        else:
            self.progress.stop()
            self.progress.configure(mode="determinate")
            self.progress.set(0)
            self.status_label.configure(
                text_color=("#10b981", "#34d399"),
                text=f"✨ {message}"
            )
            self.stop_pulse_animation()
    
    def start_pulse_animation(self):
        """Start pulse animation on status"""
        colors = [
            ("#f59e0b", "#fbbf24"),
            ("#3b82f6", "#60a5fa"),
            ("#10b981", "#34d399"),
            ("#ef4444", "#f87171")
        ]
        self.pulse_index = 0
        
        def pulse():
            if hasattr(self, 'pulse_index'):
                color = colors[self.pulse_index % len(colors)]
                self.status_label.configure(text_color=color)
                self.pulse_index += 1
                if self.pulse_index < 20:  # Pulse 20 times
                    self.after(200, pulse)
        
        pulse()
    
    def stop_pulse_animation(self):
        """Stop pulse animation"""
        if hasattr(self, 'pulse_index'):
            delattr(self, 'pulse_index')
        self.status_label.configure(text_color=("#10b981", "#34d399"))
    
    def update_time(self):
        """Enhanced time update with beautiful formatting"""
        try:
            vietnam_time = datetime.utcnow() + timedelta(hours=7)
            current_time = vietnam_time.strftime("%H:%M:%S")
            current_date = vietnam_time.strftime("%d/%m/%Y")
            
            # Enhanced greeting
            hour = vietnam_time.hour
            if 5 <= hour < 12:
                greeting = "🌅 Chào buổi sáng - Have a great day!"
                greeting_color = ("#f59e0b", "#fbbf24")
            elif 12 <= hour < 18:
                greeting = "☀️ Chào buổi trưa - Stay productive!"
                greeting_color = ("#3b82f6", "#60a5fa")
            elif 18 <= hour < 22:
                greeting = "🌆 Chào buổi tối - Evening vibes!"
                greeting_color = ("#8b5cf6", "#a78bfa")
            else:
                greeting = "🌙 Đã khuya - Time to rest!"
                greeting_color = ("#6b7280", "#9ca3af")
            
            # Update labels
            if hasattr(self, 'time_label'):
                self.time_label.configure(
                    text=f"🇻🇳 {current_date} • {current_time}",
                    text_color=("#10b981", "#34d399")
                )
            if hasattr(self, 'greeting_label'):
                self.greeting_label.configure(
                    text=greeting,
                    text_color=greeting_color
                )
            
            self.after(1000, self.update_time)
        except Exception as e:
            print(f"Error updating time: {e}")
            self.after(1000, self.update_time)
    
    def check_sleep_reminder(self):
        """Enhanced sleep reminder"""
        try:
            vietnam_time = datetime.utcnow() + timedelta(hours=7)
            hour = vietnam_time.hour
            
            if hour >= 23 or hour < 2:
                self.show_ultra_sleep_reminder()
        except Exception as e:
            print(f"Error checking sleep reminder: {e}")
        
        self.after(1800000, self.check_sleep_reminder)  # Check every 30 minutes
    
    def show_ultra_sleep_reminder(self):
        """Ultra beautiful sleep reminder popup"""
        reminder_window = Toplevel(self)
        reminder_window.title("💤 Ultra Sleep Reminder")
        reminder_window.geometry("500x350")
        reminder_window.resizable(False, False)
        
        # Beautiful background
        main_frame = ctk.CTkFrame(
            reminder_window,
            corner_radius=25,
            fg_color=("#8b5cf6", "#1e1b4b")
        )
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Content
        content_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        content_frame.pack(expand=True)
        
        # Animated emoji
        emoji_label = ctk.CTkLabel(
            content_frame,
            text="💤",
            font=ctk.CTkFont(size=80),
        )
        emoji_label.pack(pady=20)
        
        ctk.CTkLabel(
            content_frame,
            text="🕐 Đã khuya rồi!",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=("#ffffff", "#ffffff"),
        ).pack()
        
        ctk.CTkLabel(
            content_frame,
            text="Nên đi ngủ sớm để có sức khỏe tốt nhé!\nChúc bạn ngủ ngon 😴",
            font=ctk.CTkFont(size=16),
            text_color=("#f1f5f9", "#f1f5f9"),
            justify="center"
        ).pack(pady=15)
        
        ctk.CTkButton(
            content_frame,
            text="😴 Tôi sẽ đi ngủ ngay",
            command=reminder_window.destroy,
            width=200,
            height=45,
            corner_radius=12,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=("#22c55e", "#16a34a"),
            hover_color=("#16a34a", "#15803d")
        ).pack(pady=20)
    
    def start_fetch(self, url):
        """Enhanced fetch with beautiful animations"""
        self.launch_url = url
        self.fetch_and_launch()
    
    def fetch_and_launch(self):
        """Enhanced fetch with loading animation"""
        self.set_loading(True, "Đang tải Ultra Module... Vui lòng chờ đợi ✨")
        self.after(100, self._do_fetch_and_launch)
    
    def _do_fetch_and_launch(self):
        """Execute fetch and launch with enhanced error handling"""
        try:
            url = getattr(self, "launch_url", URL)
            self.status_label.configure(text="📡 Đang kết nối với server...")
            resp = requests.get(url, timeout=30)
            resp.raise_for_status()
            code = resp.text
            self.status_label.configure(text="✅ Tải xuống thành công!")
        except Exception as e:
            self.set_loading(False, "❌ Lỗi kết nối server")
            messagebox.showerror("Ultra Error", f"❌ Không thể tải module:\n{e}\n\n💡 Hãy kiểm tra kết nối internet!")
            return

        try:
            with tempfile.NamedTemporaryFile("w", delete=False, suffix=".py", encoding="utf-8") as f:
                f.write(code)
                tmp_path = f.name

            creationflags = 0
            if sys.platform.startswith("win"):
                creationflags = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)

            subprocess.Popen([sys.executable, tmp_path], creationflags=creationflags)
            self.set_loading(False, "🚀 Ultra Tool đã khởi chạy thành công!")
            
            # Beautiful success dialog
            success_window = Toplevel(self)
            success_window.title("🎉 Ultra Success!")
            success_window.geometry("450x300")
            success_window.resizable(False, False)
            
            main_frame = ctk.CTkFrame(
                success_window,
                corner_radius=25,
                fg_color=("#10b981", "#064e3b")
            )
            main_frame.pack(fill="both", expand=True, padx=10, pady=10)
            
            content_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
            content_frame.pack(expand=True)
            
            ctk.CTkLabel(
                content_frame,
                text="🎉",
                font=ctk.CTkFont(size=60),
            ).pack(pady=20)
            
            ctk.CTkLabel(
                content_frame,
                text="🚀 THÀNH CÔNG RỒI!",
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color=("#ffffff", "#ffffff"),
            ).pack()
            
            ctk.CTkLabel(
                content_frame,
                text="✅ Ultra Tool đã được khởi chạy!\n⏳ Vui lòng chờ 10 giây để khởi động\n💡 Kiểm tra thanh taskbar nếu cửa sổ không hiện",
                font=ctk.CTkFont(size=14),
                text_color=("#f1f5f9", "#f1f5f9"),
                justify="center"
            ).pack(pady=15)
            
            ctk.CTkButton(
                content_frame,
                text="🔥 Tuyệt vời!",
                command=success_window.destroy,
                width=150,
                height=40,
                corner_radius=12,
                font=ctk.CTkFont(size=14, weight="bold"),
                fg_color=("#ffffff", "#f1f5f9"),
                hover_color=("#f8fafc", "#e2e8f0"),
                text_color=("#ffffff", "#1e293b")
            ).pack(pady=20)
            
        except Exception as e:
            self.set_loading(False, "❌ Không thể khởi chạy Ultra Module")
            messagebox.showerror("Ultra Error", f"❌ Không thể khởi chạy module:\n{e}\n\n🔧 Hãy thử lại hoặc liên hệ hỗ trợ!")

def main():
    # Ultra mode - No authentication required
    app = UltraApp(user_key=None)
    app.mainloop()

if __name__ == "__main__":
    main()
