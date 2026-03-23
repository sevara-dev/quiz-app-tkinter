import tkinter as tk
import time
import re
import sys

# Savollarni alohida fayldan import qilamiz
try:
    from questions import QUESTIONS, TOTAL_QUESTIONS
except ImportError:
    root = tk.Tk()
    root.withdraw()
    import tkinter.messagebox as mb
    mb.showerror(
        "Fayl topilmadi",
        "questions.py fayli topilmadi!\n\n"
        "Barcha fayllar bir joyda bo'lishi kerak:\n"
        "  ● python_quiz.py\n"
        "  ● questions.py\n"
        "  ● ishga_tushir.bat  (Windows)\n"
        "  ● ishga_tushir.sh   (Linux/Mac)"
    )
    sys.exit(1)


# ============================================================
# PYTHON SYNTAX HIGHLIGHTER
# ============================================================

KEYWORDS = {
    'def','class','return','import','from','as','if','elif','else',
    'for','while','in','not','and','or','is','True','False','None',
    'try','except','finally','raise','with','pass','break','continue',
    'global','nonlocal','lambda','yield','del','assert',
}
BUILTINS = {
    'print','len','range','type','int','float','str','list','dict',
    'set','tuple','bool','input','open','enumerate','zip','map',
    'filter','sorted','reversed','sum','min','max','abs','round',
    'isinstance','hasattr','getattr','setattr','super','vars','dir',
}
SH = {
    'bg':        '#1e1e2e',
    'gutter_bg': '#181825',
    'gutter_fg': '#585b70',
    'default':   '#cdd6f4',
    'keyword':   '#cba6f7',
    'builtin':   '#89b4fa',
    'string':    '#a6e3a1',
    'number':    '#fab387',
    'comment':   '#6c7086',
    'decorator': '#f38ba8',
    'class_name':'#f9e2af',
    'func_name': '#89dceb',
    'self_kw':   '#f38ba8',
    'bracket':   '#94e2d5',
    'operator':  '#89dceb',
}


def _apply_highlight(tw, code):
    tw.config(state='normal')
    tw.delete('1.0', 'end')

    tw.tag_configure('keyword',    foreground=SH['keyword'],    font=('Consolas', 12, 'bold'))
    tw.tag_configure('builtin',    foreground=SH['builtin'],    font=('Consolas', 12))
    tw.tag_configure('string',     foreground=SH['string'],     font=('Consolas', 12))
    tw.tag_configure('number',     foreground=SH['number'],     font=('Consolas', 12))
    tw.tag_configure('comment',    foreground=SH['comment'],    font=('Consolas', 12, 'italic'))
    tw.tag_configure('decorator',  foreground=SH['decorator'],  font=('Consolas', 12, 'bold'))
    tw.tag_configure('class_name', foreground=SH['class_name'], font=('Consolas', 12, 'bold'))
    tw.tag_configure('func_name',  foreground=SH['func_name'],  font=('Consolas', 12, 'bold'))
    tw.tag_configure('self_kw',    foreground=SH['self_kw'],    font=('Consolas', 12, 'italic'))
    tw.tag_configure('bracket',    foreground=SH['bracket'],    font=('Consolas', 12))
    tw.tag_configure('operator',   foreground=SH['operator'],   font=('Consolas', 12))

    tw.insert('end', code)
    text = tw.get('1.0', 'end-1c')
    taken = []

    def mark(s, e, tag):
        for ts, te in taken:
            if s < te and e > ts:
                return
        taken.append((s, e))
        tw.tag_add(tag, f'1.0+{s}c', f'1.0+{e}c')

    # 1. Comments
    for m in re.finditer(r'#[^\n]*', text):
        mark(m.start(), m.end(), 'comment')
    # 2. Strings
    for m in re.finditer(r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"[^"\n]*"|\'[^\'\n]*\')', text):
        mark(m.start(), m.end(), 'string')
    # 3. Decorators
    for m in re.finditer(r'@\w+', text):
        mark(m.start(), m.end(), 'decorator')
    # 4. Identifiers
    for m in re.finditer(r'\b([a-zA-Z_]\w*)\b', text):
        w = m.group(1); s, e = m.start(), m.end()
        if any(ts <= s < te for ts, te in taken): continue
        if w in ('self', 'cls'):
            mark(s, e, 'self_kw')
        elif w in KEYWORDS:
            mark(s, e, 'keyword')
        elif w in BUILTINS:
            mark(s, e, 'builtin')
        else:
            before = text[max(0, s-10):s]
            if re.search(r'\bdef\s+$', before):   mark(s, e, 'func_name')
            elif re.search(r'\bclass\s+$', before): mark(s, e, 'class_name')
    # 5. Numbers
    for m in re.finditer(r'\b\d[\d_]*(\.\d+)?\b', text):
        if not any(ts <= m.start() < te for ts, te in taken):
            mark(m.start(), m.end(), 'number')
    # 6. Brackets
    for m in re.finditer(r'[\[\]{}()]', text):
        if not any(ts <= m.start() < te for ts, te in taken):
            mark(m.start(), m.end(), 'bracket')

    tw.config(state='disabled')


def build_code_widget(parent, code):
    lines = code.split('\n')
    n     = len(lines)
    hl    = min(max(n, 3), 13)

    outer = tk.Frame(parent, bg='#11111b',
                     highlightbackground='#45475a', highlightthickness=1)

    # MacOS-style header bar
    hdr = tk.Frame(outer, bg='#181825', height=30)
    hdr.pack(fill='x')
    hdr.pack_propagate(False)
    dot_frame = tk.Frame(hdr, bg='#181825')
    dot_frame.pack(side='left', padx=10, pady=9)
    for col in ('#ff5f57', '#febc2e', '#28c840'):
        tk.Frame(dot_frame, bg=col, width=12, height=12).pack(side='left', padx=2)
    tk.Label(hdr, text='python', font=('Consolas', 9),
             bg='#181825', fg='#585b70').pack(side='left', padx=4)

    # Editor area
    editor = tk.Frame(outer, bg=SH['bg'])
    editor.pack(fill='both', expand=True)

    # Line numbers
    gutter = tk.Text(editor, width=4,
                     font=('Consolas', 12),
                     bg=SH['gutter_bg'], fg=SH['gutter_fg'],
                     bd=0, relief='flat', state='normal',
                     selectbackground=SH['gutter_bg'],
                     highlightthickness=0, cursor='arrow',
                     pady=4)
    gutter.pack(side='left', fill='y')
    for i in range(1, n + 1):
        gutter.insert('end', f'{i:3d}\n')
    gutter.config(state='disabled')

    tk.Frame(editor, bg='#313244', width=1).pack(side='left', fill='y')

    # Code text
    ct = tk.Text(editor,
                 font=('Consolas', 12),
                 bg=SH['bg'], fg=SH['default'],
                 bd=0, relief='flat',
                 wrap='none', height=hl,
                 selectbackground='#45475a',
                 selectforeground='white',
                 highlightthickness=0,
                 padx=12, pady=4,
                 cursor='arrow', insertwidth=0)
    ct.pack(side='left', fill='both', expand=True)

    h_sb = tk.Scrollbar(outer, orient='horizontal', command=ct.xview)
    h_sb.pack(fill='x')
    ct.configure(xscrollcommand=h_sb.set)

    _apply_highlight(ct, code)
    return outer


# ============================================================
# ASOSIY QUIZ ILOVASI
# ============================================================

class PythonQuizApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Python Test Tizimi")
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.resizable(False, False)

        self.student_name     = ""
        self.start_time       = None
        self.current_q        = 0
        self.selected_answers = {}
        self.quiz_started     = False
        self.quiz_finished    = False

        self.C = {
            'bg':       '#0f0f23',
            'card':     '#1a1a3e',
            'accent':   '#4f46e5',
            'accent2':  '#7c3aed',
            'correct':  '#059669',
            'wrong':    '#dc2626',
            'text':     '#e2e8f0',
            'text2':    '#94a3b8',
            'btn':      '#312e81',
            'btn_hov':  '#4338ca',
            'gold':     '#f59e0b',
        }
        self.root.configure(bg=self.C['bg'])
        self._block_keyboard()
        self._show_login_screen()
        self._keep_on_top()
        self.root.mainloop()

    # ── KEEP ON TOP ────────────────────────────────────────
    def _keep_on_top(self):
        if not self.quiz_finished:
            self.root.attributes('-topmost', True)
            self.root.lift()
            self.root.after(500, self._keep_on_top)

    # ── KEYBOARD BLOCK ─────────────────────────────────────
    def _block_keyboard(self):
        for k in [
            '<Alt_L>','<Alt_R>','<Control_L>','<Control_R>',
            '<Super_L>','<Super_R>','<Tab>','<Escape>',
            '<F1>','<F2>','<F3>','<F4>','<F5>','<F6>',
            '<F7>','<F8>','<F9>','<F10>','<F11>','<F12>',
            '<Print>','<Scroll_Lock>','<Pause>','<Insert>',
            '<Delete>','<Home>','<End>','<Prior>','<Next>',
        ]:
            self.root.bind(k, self._bk)

        for c in ['<Alt-Tab>','<Alt-F4>','<Control-Escape>','<Control-Tab>']:
            try: self.root.bind(c, self._bk)
            except Exception: pass

        # Win/Meta key combinations
        for wk in [
            '<Super_L>','<Super_R>','<Meta_L>','<Meta_R>',
            '<Super-Tab>','<Super-Control-d>','<Super-Control-D>',
            '<Super-d>','<Super-D>','<Super-l>','<Super-L>',
            '<Super-e>','<Super-E>','<Super-r>','<Super-R>',
            '<Super-i>','<Super-I>','<Super-s>','<Super-S>',
            '<Meta-Tab>','<Meta-Control-d>','<Meta-Control-D>',
        ]:
            try: self.root.bind(wk, self._bk)
            except Exception: pass

        self.root.bind('<Alt-Shift-Return>',   self._exit)
        self.root.bind('<Alt-Shift-KP_Enter>', self._exit)
        self.root.protocol("WM_DELETE_WINDOW", self._bk)

    def _bk(self, e=None): return "break"

    def _exit(self, e=None):
        self.quiz_finished = True
        self.root.attributes('-topmost', False)
        self.root.attributes('-fullscreen', False)
        self.root.destroy()

    def _clear(self):
        for w in self.root.winfo_children(): w.destroy()

    # ──────────────────────────────────────────────────────
    # LOGIN EKRANI
    # ──────────────────────────────────────────────────────
    def _show_login_screen(self):
        self._clear()
        C = self.C

        bg = tk.Frame(self.root, bg=C['bg'])
        bg.pack(fill='both', expand=True)
        tk.Frame(bg, bg='#4f46e5', height=4).pack(fill='x')

        card = tk.Frame(bg, bg='#1a1a3e',
                        highlightbackground='#312e81', highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor='center', width=580, height=560)

        tk.Label(card, text='🐍', font=('Arial', 64),
                 bg='#1a1a3e', fg='#4f46e5').pack(pady=(34, 4))
        tk.Label(card, text='PYTHON TEST TIZIMI',
                 font=('Arial', 22, 'bold'), bg='#1a1a3e', fg=C['text']).pack()
        tk.Label(card, text=f"Jami {TOTAL_QUESTIONS} ta savol  •  3 bo'lim",
                 font=('Arial', 12), bg='#1a1a3e', fg=C['text2']).pack(pady=(4, 24))
        tk.Frame(card, bg='#312e81', height=1).pack(fill='x', padx=40)

        tk.Label(card, text='Ismingizni kiriting:',
                 font=('Arial', 12), bg='#1a1a3e', fg=C['text2']).pack(pady=(16, 5))

        self.name_entry = tk.Entry(card, font=('Arial', 16),
                                   bg='#0f172a', fg=C['text'],
                                   insertbackground=C['text'],
                                   relief='flat', bd=0, justify='center',
                                   highlightthickness=2,
                                   highlightcolor='#4f46e5',
                                   highlightbackground='#1e293b')
        self.name_entry.pack(ipady=10, padx=50, fill='x')
        self.name_entry.focus_set()
        self.name_entry.bind('<Return>', self._start_quiz)

        tk.Button(card, text='▶   TESTNI BOSHLASH',
                  font=('Arial', 14, 'bold'),
                  bg='#4f46e5', fg='white', relief='flat', bd=0, cursor='hand2',
                  activebackground='#4338ca', activeforeground='white',
                  command=self._start_quiz
                  ).pack(pady=(16, 10), ipady=13, padx=50, fill='x')

        # warn = tk.Frame(card, bg='#1e0a40')
        # warn.pack(fill='x', padx=24, pady=(6, 24))
        # tk.Label(warn, text='⚠  Diqqat!', font=('Arial', 10, 'bold'),
        #          bg='#1e0a40', fg='#f59e0b').pack(pady=(10, 2))
        # tk.Label(warn, text='Test davomida klaviatura cheklangan.\nChiqish: Alt + Shift + Enter',
        #          font=('Arial', 10), bg='#1e0a40', fg=C['text2'],
        #          justify='center').pack(pady=(0, 10))

    def _start_quiz(self, e=None):
        name = self.name_entry.get().strip()
        if not name:
            self.name_entry.config(highlightbackground='#dc2626', highlightcolor='#dc2626')
            self.root.after(600, lambda: self.name_entry.config(
                highlightbackground='#1e293b', highlightcolor='#4f46e5'))
            return
        self.student_name     = name
        self.start_time       = time.time()
        self.quiz_started     = True
        self.current_q        = 0
        self.selected_answers = {}
        self._show_question()

    # ──────────────────────────────────────────────────────
    # SAVOL EKRANI
    # ──────────────────────────────────────────────────────
    def _show_question(self):
        self._clear()
        if self.current_q >= TOTAL_QUESTIONS:
            self._show_results(); return

        q     = QUESTIONS[self.current_q]
        code  = q.get('code')
        elap  = int(time.time() - self.start_time)
        lets  = ['A','B','C','D']
        ans_n = len(self.selected_answers)
        C     = self.C

        SEC = [
            (0,  60, '1-qism', '#6366f1', 'Python Asoslari'),
            (60, 80, '2-qism', '#0ea5e9', 'Kodli Savollar'),
            (80,TOTAL_QUESTIONS, '3-qism', '#f59e0b', 'Interview Darajasi'),
        ]
        sec = next(s for s in SEC if s[0] <= self.current_q < s[1])

        root_f = tk.Frame(self.root, bg=C['bg'])
        root_f.pack(fill='both', expand=True)

        # ── HEADER ────────────────────────────────────────
        hdr = tk.Frame(root_f, bg='#0d0d1f', height=54)
        hdr.pack(fill='x'); hdr.pack_propagate(False)

        lh = tk.Frame(hdr, bg='#0d0d1f')
        lh.pack(side='left', padx=16, fill='y')
        tk.Label(lh, text='🐍', font=('Arial', 18), bg='#0d0d1f', fg='#6366f1').pack(side='left')
        tk.Label(lh, text=f'  {self.student_name}', font=('Arial', 13,'bold'),
                 bg='#0d0d1f', fg=C['text']).pack(side='left')

        mh = tk.Frame(hdr, bg='#0d0d1f')
        mh.pack(side='left', expand=True, fill='y')
        tk.Label(mh, text=f'Savol  {self.current_q+1}  /  {TOTAL_QUESTIONS}',
                 font=('Arial', 15, 'bold'), bg='#0d0d1f', fg='white').pack(expand=True)

        rh = tk.Frame(hdr, bg='#0d0d1f')
        rh.pack(side='right', padx=16, fill='y')
        self._tvar  = tk.StringVar(value=f'⏱  {elap//60:02d}:{elap%60:02d}')
        self._tbase = time.time() - elap
        tk.Label(rh, textvariable=self._tvar, font=('Arial', 12,'bold'),
                 bg='#0d0d1f', fg=C['gold']).pack(side='right', padx=(10,0))
        tk.Label(rh, text=f'✅{ans_n}  ⬜{TOTAL_QUESTIONS-ans_n}',
                 font=('Arial', 11), bg='#0d0d1f', fg=C['text2']).pack(side='right')

        # ── PROGRESS ──────────────────────────────────────
        pb = tk.Frame(root_f, bg='#1a1a3a', height=5)
        pb.pack(fill='x')
        tk.Frame(pb, bg=sec[3], height=5).place(
            relwidth=self.current_q/TOTAL_QUESTIONS, height=5)

        # ── BODY ──────────────────────────────────────────
        body = tk.Frame(root_f, bg=C['bg'])
        body.pack(fill='both', expand=True)

        # ── RIGHT PANEL ───────────────────────────────────
        RW = 226
        rp = tk.Frame(body, bg='#0a0a1a', width=RW)
        rp.pack(side='right', fill='y'); rp.pack_propagate(False)
        tk.Frame(body, bg='#2d2d5e', width=1).pack(side='right', fill='y')

        # Finish btn (bottom)
        tk.Frame(rp, bg='#2d2d5e', height=1).pack(fill='x', side='bottom')
        tk.Button(rp, text='🏁  Testni Tugatish',
                  font=('Arial', 11, 'bold'),
                  bg='#6d28d9', fg='white', relief='flat', bd=0, cursor='hand2',
                  activebackground='#5b21b6',
                  command=self._confirm_finish
                  ).pack(side='bottom', fill='x', ipady=11)

        # Nav scroll
        nc = tk.Canvas(rp, bg='#0a0a1a', highlightthickness=0)
        nsb = tk.Scrollbar(rp, orient='vertical', command=nc.yview)
        nc.configure(yscrollcommand=nsb.set)
        nsb.pack(side='right', fill='y')
        nc.pack(side='left', fill='both', expand=True)
        ni = tk.Frame(nc, bg='#0a0a1a')
        nw = nc.create_window((0,0), window=ni, anchor='nw')
        def _nr(e): nc.configure(scrollregion=nc.bbox('all')); nc.itemconfig(nw, width=nc.winfo_width())
        ni.bind('<Configure>', _nr)
        nc.bind('<Configure>', lambda e: nc.itemconfig(nw, width=e.width))

        tk.Label(ni, text='📋  Savollar', font=('Arial',11,'bold'),
                 bg='#0a0a1a', fg='white').pack(pady=(10,5), padx=8)

        leg = tk.Frame(ni, bg='#0a0a1a')
        leg.pack(fill='x', padx=8, pady=(0,6))
        for dot, lbl in [('#4f46e5','Joriy'), ('#065f46','Javoblandi'), ('#1a2535','Javoblanmadi')]:
            r = tk.Frame(leg, bg='#0a0a1a')
            r.pack(fill='x', pady=1)
            tk.Label(r, text='●', font=('Arial',9), bg='#0a0a1a', fg=dot).pack(side='left')
            tk.Label(r, text=f'  {lbl}', font=('Arial',9), bg='#0a0a1a', fg=C['text2']).pack(side='left')

        tk.Frame(ni, bg='#2d2d5e', height=1).pack(fill='x', padx=6, pady=4)

        COLS = 8
        for ss, se, sl, sc, sn in SEC:
            sh2 = tk.Frame(ni, bg='#141428')
            sh2.pack(fill='x', padx=5, pady=(5,2))
            tk.Label(sh2, text=f'  {sl}  {sn}', font=('Arial',8,'bold'),
                     bg='#141428', fg=sc).pack(side='left', pady=3)
            gf = tk.Frame(ni, bg='#0a0a1a')
            gf.pack(fill='x', padx=7, pady=2)
            for idx in range(ss, se):
                ri2 = (idx-ss)//COLS; ci2 = (idx-ss)%COLS
                if idx == self.current_q:
                    bc2,fc2 = '#4f46e5','white'
                elif idx in self.selected_answers:
                    bc2,fc2 = '#065f46','#6ee7b7'
                else:
                    bc2,fc2 = '#1a2535','#64748b'
                def _go(e=None, qi=idx):
                    self.current_q = qi; self._show_question()
                nb = tk.Label(gf, text=str(idx+1), font=('Arial',8,'bold'),
                              bg=bc2, fg=fc2, width=3, height=1, cursor='hand2')
                nb.grid(row=ri2, column=ci2, padx=1, pady=1, sticky='nsew')
                nb.bind('<Button-1>', _go)

        # ── LEFT PANEL ────────────────────────────────────
        lp = tk.Frame(body, bg=C['bg'])
        lp.pack(side='left', fill='both', expand=True)

        # Badge
        br = tk.Frame(lp, bg=C['bg'])
        br.pack(fill='x', padx=22, pady=(12,4))
        bf2 = tk.Frame(br, bg=sec[3])
        bf2.pack(side='left')
        tk.Label(bf2, text=f'  {sec[2]}: {sec[4]}  ',
                 font=('Arial',9,'bold'), bg=sec[3], fg='white').pack(padx=2, pady=3)

        # Question card
        qc = tk.Frame(lp, bg='#1a1a3e',
                      highlightbackground='#2d2d5e', highlightthickness=1)
        qc.pack(fill='x', padx=22, pady=(0,6))
        nf = tk.Frame(qc, bg='#252550', width=46)
        nf.pack(side='left', fill='y'); nf.pack_propagate(False)
        tk.Label(nf, text=str(self.current_q+1), font=('Arial',17,'bold'),
                 bg='#252550', fg=sec[3]).pack(expand=True)
        tk.Label(qc, text=q['q'], font=('Arial',13,'bold'),
                 bg='#1a1a3e', fg=C['text'],
                 wraplength=580, justify='left',
                 pady=13, padx=13, anchor='w').pack(side='left', fill='both', expand=True)

        # Code snippet
        if code:
            cf = tk.Frame(lp, bg=C['bg'])
            cf.pack(fill='x', padx=22, pady=(0,6))
            build_code_widget(cf, code).pack(fill='x')

        # Options
        of = tk.Frame(lp, bg=C['bg'])
        of.pack(fill='both', expand=True, padx=22)
        for i, opt in enumerate(q['opts']):
            sel = self.selected_answers.get(self.current_q) == i
            if sel: obg,lbg2,tfg,brd = '#3730a3','#4f46e5','white','#6366f1'
            else:   obg,lbg2,tfg,brd = '#1a1a3a','#252550','#cbd5e1','#2d2d5e'
            card2 = tk.Frame(of, bg=obg,
                             highlightbackground=brd, highlightthickness=1,
                             cursor='hand2')
            card2.pack(fill='x', pady=3)
            circ = tk.Frame(card2, bg=lbg2, width=40)
            circ.pack(side='left', fill='y'); circ.pack_propagate(False)
            tk.Label(circ, text=lets[i], font=('Arial',12,'bold'),
                     bg=lbg2, fg=C['gold']).pack(expand=True)
            ol = tk.Label(card2, text=opt, font=('Arial',12),
                          bg=obg, fg=tfg, wraplength=540,
                          justify='left', anchor='w')
            ol.pack(side='left', fill='x', expand=True, pady=11, padx=10)
            if sel:
                tk.Label(card2, text='✔', font=('Arial',12,'bold'),
                         bg=obg, fg='#6ee7b7').pack(side='right', padx=10)
            def _cl(e, idx=i): self._sel(idx)
            for w in (card2, circ, ol): w.bind('<Button-1>', _cl)

        # Nav bar
        nb2 = tk.Frame(lp, bg='#0d0d1f', height=56)
        nb2.pack(fill='x', side='bottom'); nb2.pack_propagate(False)
        if self.current_q > 0:
            tk.Button(nb2, text='◀  Ortga', font=('Arial',11),
                      bg='#1e293b', fg=C['text'], relief='flat', bd=0, cursor='hand2',
                      activebackground='#334155', activeforeground='white',
                      command=self._prev).pack(side='left', padx=16, pady=13, ipadx=14, ipady=4)
        if self.current_q < TOTAL_QUESTIONS-1:
            tk.Button(nb2, text='Keyingi  ▶', font=('Arial',11,'bold'),
                      bg=C['accent'], fg='white', relief='flat', bd=0, cursor='hand2',
                      activebackground=C['btn_hov'], activeforeground='white',
                      command=self._next).pack(side='right', padx=16, pady=13, ipadx=14, ipady=4)
        st2 = self.selected_answers.get(self.current_q)
        stxt = f'✔  {lets[st2]} tanlandi' if st2 is not None else '○  Javob tanlanmagan'
        scol = '#6ee7b7' if st2 is not None else '#64748b'
        tk.Label(nb2, text=stxt, font=('Arial',11),
                 bg='#0d0d1f', fg=scol).pack(expand=True)

        # Timer tick
        def _tick():
            if not self.quiz_started or self.quiz_finished: return
            try:
                e2 = int(time.time() - self._tbase)
                self._tvar.set(f'⏱  {e2//60:02d}:{e2%60:02d}')
                self.root.after(1000, _tick)
            except Exception: pass
        self.root.after(1000, _tick)

    def _sel(self, idx):
        self.selected_answers[self.current_q] = idx
        self._show_question()

    def _next(self):
        if self.current_q < TOTAL_QUESTIONS-1:
            self.current_q += 1; self._show_question()

    def _prev(self):
        if self.current_q > 0:
            self.current_q -= 1; self._show_question()

    def _confirm_finish(self):
        unanswered = TOTAL_QUESTIONS - len(self.selected_answers)
        if unanswered > 0: self._show_confirm_dialog(unanswered)
        else: self._show_results()

    def _show_confirm_dialog(self, unanswered):
        C = self.C
        ov = tk.Frame(self.root, bg='#000000')
        ov.place(relx=0, rely=0, relwidth=1, relheight=1)
        dlg = tk.Frame(ov, bg='#1a1a3e',
                       highlightbackground='#4f46e5', highlightthickness=1)
        dlg.place(relx=0.5, rely=0.5, anchor='center', width=440, height=250)
        tk.Label(dlg, text='⚠️  Diqqat!', font=('Arial',17,'bold'),
                 bg='#1a1a3e', fg='#f59e0b').pack(pady=(26,10))
        tk.Label(dlg, text=f'{unanswered} ta savolga javob bermagansiz.\nBaribir testni tugatmoqchimisiz?',
                 font=('Arial',13), bg='#1a1a3e', fg=C['text'],
                 justify='center').pack(pady=8)
        bf3 = tk.Frame(dlg, bg='#1a1a3e')
        bf3.pack(pady=20)
        tk.Button(bf3, text='Davom etish', font=('Arial',12),
                  bg='#374151', fg='white', relief='flat', bd=0, cursor='hand2',
                  command=ov.destroy).pack(side='left', padx=10, ipadx=14, ipady=8)
        tk.Button(bf3, text='✅  Tugatish', font=('Arial',12,'bold'),
                  bg='#dc2626', fg='white', relief='flat', bd=0, cursor='hand2',
                  command=lambda: [ov.destroy(), self._show_results()]
                  ).pack(side='left', padx=10, ipadx=14, ipady=8)

    # ──────────────────────────────────────────────────────
    # NATIJALAR EKRANI
    # ──────────────────────────────────────────────────────
    def _show_results(self):
        self._clear(); self.quiz_finished = True
        C = self.C
        elapsed = int(time.time() - self.start_time)
        correct = wrong = skipped = 0
        for i, q in enumerate(QUESTIONS):
            if i in self.selected_answers:
                correct += 1 if self.selected_answers[i]==q['ans'] else 0
                wrong   += 0 if self.selected_answers[i]==q['ans'] else 1
            else: skipped += 1

        pct = round(correct/TOTAL_QUESTIONS*100, 1)
        mins, secs = elapsed//60, elapsed%60
        if pct >= 90:   grade,gcol = "A'LO  ⭐⭐⭐",'#10b981'
        elif pct >= 75: grade,gcol = "YAXSHI  ⭐⭐",'#3b82f6'
        elif pct >= 60: grade,gcol = "QONIQARLI  ⭐",C['gold']
        else:           grade,gcol = "QONIQARSIZ",C['wrong']

        cv = tk.Canvas(self.root, bg=C['bg'], highlightthickness=0)
        sb2 = tk.Scrollbar(self.root, orient='vertical', command=cv.yview)
        cv.configure(yscrollcommand=sb2.set)
        sb2.pack(side='right', fill='y'); cv.pack(fill='both', expand=True)
        main = tk.Frame(cv, bg=C['bg'])
        cw2 = cv.create_window((0,0), window=main, anchor='nw')
        def _cfg(e): cv.configure(scrollregion=cv.bbox('all')); cv.itemconfig(cw2, width=cv.winfo_width())
        main.bind('<Configure>', _cfg)
        cv.bind('<Configure>', lambda e: cv.itemconfig(cw2, width=e.width))

        hdr = tk.Frame(main, bg='#0d0d1f', height=68)
        hdr.pack(fill='x')
        tk.Label(hdr, text='📊  TEST NATIJALARI', font=('Arial',20,'bold'),
                 bg='#0d0d1f', fg=C['text']).pack(expand=True, pady=20)

        top = tk.Frame(main, bg=C['bg'])
        top.pack(fill='x', padx=50, pady=16)

        lc = tk.Frame(top, bg='#1a1a3e',
                      highlightbackground='#2d2d5e', highlightthickness=1)
        lc.pack(side='left', fill='both', expand=True, padx=(0,8))
        tk.Label(lc, text=self.student_name, font=('Arial',15,'bold'),
                 bg='#1a1a3e', fg=C['text']).pack(pady=(18,4))
        tk.Label(lc, text=f'{correct}/{TOTAL_QUESTIONS}', font=('Arial',44,'bold'),
                 bg='#1a1a3e', fg=gcol).pack()
        tk.Label(lc, text=f'{pct}%', font=('Arial',22), bg='#1a1a3e', fg=gcol).pack()
        tk.Label(lc, text=grade, font=('Arial',15,'bold'),
                 bg='#1a1a3e', fg=gcol).pack(pady=(4,18))

        rc = tk.Frame(top, bg='#1a1a3e',
                      highlightbackground='#2d2d5e', highlightthickness=1)
        rc.pack(side='right', fill='both', expand=True, padx=(8,0))
        for lbl,val,col in [
            ("✅  To'g'ri",       correct,          '#10b981'),
            ("❌  Noto'g'ri",     wrong,             C['wrong']),
            ("⏭  O'tkazilgan",   skipped,           C['text2']),
            ("⏱  Vaqt",         f'{mins:02d}:{secs:02d}', C['gold']),
        ]:
            r = tk.Frame(rc, bg='#1a1a3e')
            r.pack(fill='x', padx=20, pady=9)
            tk.Label(r, text=lbl, font=('Arial',13), bg='#1a1a3e', fg=C['text2']).pack(side='left')
            tk.Label(r, text=str(val), font=('Arial',14,'bold'), bg='#1a1a3e', fg=col).pack(side='right')

        sr = tk.Frame(main, bg=C['bg'])
        sr.pack(fill='x', padx=50, pady=(0,12))
        for sn,ss,se in [('📗 Python Asoslari',0,60),('📘 Kodli Savollar',60,80),('📕 Interview',80,TOTAL_QUESTIONS)]:
            sc2 = sum(1 for i in range(ss,se)
                      if i in self.selected_answers and self.selected_answers[i]==QUESTIONS[i]['ans'])
            st3 = se-ss
            scard = tk.Frame(sr, bg='#1a1a3e',
                             highlightbackground='#2d2d5e', highlightthickness=1)
            scard.pack(side='left', fill='both', expand=True, padx=4)
            tk.Label(scard, text=sn, font=('Arial',10), bg='#1a1a3e', fg=C['text']).pack(pady=(12,3))
            tk.Label(scard, text=f'{sc2}/{st3}', font=('Arial',20,'bold'),
                     bg='#1a1a3e', fg=C['accent']).pack()
            tk.Label(scard, text=f'{round(sc2/st3*100)}%', font=('Arial',12),
                     bg='#1a1a3e', fg=C['text2']).pack(pady=(0,12))

        tk.Label(main, text='📋  Barcha savollar sharhi', font=('Arial',13,'bold'),
                 bg=C['bg'], fg=C['text']).pack(pady=(6,5))
        rev = tk.Frame(main, bg=C['bg'])
        rev.pack(fill='x', padx=50, pady=(0,16))
        lets = ['A','B','C','D']
        for i, q in enumerate(QUESTIONS):
            ua = self.selected_answers.get(i); ca = q['ans']
            if ua is None:   bg3,icon = '#1a2535','⏭'
            elif ua==ca:     bg3,icon = '#052e16','✅'
            else:            bg3,icon = '#3b0000','❌'
            row = tk.Frame(rev, bg=bg3); row.pack(fill='x', pady=1)
            tk.Label(row, text=f'{i+1:3d}.', font=('Arial',10),
                     bg=bg3, fg=C['text2'], width=5).pack(side='left', pady=5, padx=4)
            tk.Label(row, text=icon, font=('Arial',10),
                     bg=bg3, fg='white', width=3).pack(side='left', pady=5)
            qt = q['q'][:65]+'…' if len(q['q'])>65 else q['q']
            qt = qt.replace('\n',' ')
            tk.Label(row, text=qt, font=('Arial',10),
                     bg=bg3, fg=C['text'], anchor='w'
                     ).pack(side='left', fill='x', expand=True, padx=4, pady=5)
            tk.Label(row, text=f'✓{lets[ca]}', font=('Arial',10,'bold'),
                     bg=bg3, fg='#6ee7b7', width=5).pack(side='right', pady=5, padx=4)
            if ua is not None and ua!=ca:
                tk.Label(row, text=f'✗{lets[ua]}', font=('Arial',10),
                         bg=bg3, fg='#fca5a5', width=5).pack(side='right', pady=5)

        ef = tk.Frame(main, bg=C['bg'])
        ef.pack(pady=14)
        tk.Label(ef, text='Testdan chiqish: Alt + Shift + Enter',
                 font=('Arial',12), bg=C['bg'], fg=C['text2']).pack(pady=4)
        tk.Button(ef, text='🚪  Testdan Chiqish',
                  font=('Arial',13,'bold'), bg='#7c3aed', fg='white',
                  relief='flat', bd=0, cursor='hand2',
                  command=self._exit).pack(ipadx=20, ipady=10)
        tk.Label(ef, text='', bg=C['bg']).pack(pady=14)


# ============================================================
if __name__ == '__main__':
    app = PythonQuizApp()
