# -*- coding: utf-8 -*-
"""
Système Expert de Diagnostic Médical Avancé - CustomTkinter
Interface Moderne avec Navigation, Multi-langues et IA
"""

import customtkinter as ctk
from tkinter import messagebox
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import json
from datetime import datetime
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import tempfile

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==================== LANGUES ====================
LANGUES = {
    'fr': {
        'titre': '🏥 Système Expert Médical',
        'menu': 'Menu Principal',
        'grippe': '🤒 Grippe/Rhume',
        'cardiaque': '❤️ Cardiaque',
        'historique': '📊 Historique',
        'stats': '📈 Statistiques',
        'diagnostiquer': 'DIAGNOSTIQUER',
        'retour': '← Retour',
        'quitter': 'Quitter',
        'symptomes': 'Symptômes',
        'patient': 'Patient',
        'resultat': 'Résultat',
        'probabilite': 'Probabilité',
        'recommandations': 'Recommandations',
        'age': 'Âge',
        'sexe': 'Sexe',
        'homme': 'Homme',
        'femme': 'Femme',
        'fievre': 'Fièvre',
        'fatigue': 'Fatigue',
        'toux': 'Toux',
        'courbatures': 'Courbatures',
        'maux_tete': 'Maux de tête',
        'frissons': 'Frissons',
        'tension': 'Tension (mmHg)',
        'cholesterol': 'Cholestérol (mg/dL)',
        'freq_card': 'Fréquence cardiaque',
        'douleur_thor': 'Douleur thoracique',
        'glycemie': 'Glycémie',
        'diagnostic_grippe': 'Grippe',
        'diagnostic_rhume': 'Rhume',
        'risque_eleve': 'Risque Élevé',
        'risque_faible': 'Risque Faible',
        'sauvegarde': 'Diagnostic sauvegardé !',
        'erreur': 'Erreur de saisie',
        'imprimer': '🖨️ Imprimer Bilan',
        'voir_arbre': '🌳 Voir Arbre',
        'arbre_titre': 'Arbre de Décision',
        'bilan_genere': 'Bilan PDF généré avec succès !',
        'fermer': 'Fermer'
    },
    'en': {
        'titre': '🏥 Medical Expert System',
        'menu': 'Main Menu',
        'grippe': '🤒 Flu/Cold',
        'cardiaque': '❤️ Cardiac',
        'historique': '📊 History',
        'stats': '📈 Statistics',
        'diagnostiquer': 'DIAGNOSE',
        'retour': '← Back',
        'quitter': 'Quit',
        'symptomes': 'Symptoms',
        'patient': 'Patient',
        'resultat': 'Result',
        'probabilite': 'Probability',
        'recommandations': 'Recommendations',
        'age': 'Age',
        'sexe': 'Gender',
        'homme': 'Male',
        'femme': 'Female',
        'fievre': 'Fever',
        'fatigue': 'Fatigue',
        'toux': 'Cough',
        'courbatures': 'Body Aches',
        'maux_tete': 'Headache',
        'frissons': 'Chills',
        'tension': 'Blood Pressure (mmHg)',
        'cholesterol': 'Cholesterol (mg/dL)',
        'freq_card': 'Heart Rate',
        'douleur_thor': 'Chest Pain',
        'glycemie': 'Blood Sugar',
        'diagnostic_grippe': 'Flu',
        'diagnostic_rhume': 'Cold',
        'risque_eleve': 'High Risk',
        'risque_faible': 'Low Risk',
        'sauvegarde': 'Diagnosis saved!',
        'erreur': 'Input error',
        'imprimer': '🖨️ Print Report',
        'voir_arbre': '🌳 View Tree',
        'arbre_titre': 'Decision Tree',
        'bilan_genere': 'PDF report generated successfully!',
        'fermer': 'Close'
    },
    'ar': {
        'titre': '🏥الخبير الطبي',
        'menu': 'القائمة الرئيسية',
        'grippe': '🤒 إنفلونزا/نزلة برد',
        'cardiaque': '❤️  القلب',
        'historique': '📊 السجل',
        'stats': '📈 الإحصائيات',
        'diagnostiquer': 'تشخيص',
        'retour': '← رجوع',
        'quitter': 'خروج',
        'symptomes': 'الأعراض',
        'patient': 'المريض',
        'resultat': 'النتيجة',
        'probabilite': 'الاحتمالية',
        'recommandations': 'التوصيات',
        'age': 'العمر',
        'sexe': 'الجنس',
        'homme': 'ذكر',
        'femme': 'أنثى',
        'fievre': 'حمى',
        'fatigue': 'تعب',
        'toux': 'سعال',
        'courbatures': 'آلام الجسم',
        'maux_tete': 'صداع',
        'frissons': 'قشعريرة',
        'tension': 'ضغط الدم',
        'cholesterol': 'الكوليسترول',
        'freq_card': 'معدل القلب',
        'douleur_thor': 'ألم صدري',
        'glycemie': 'سكر الدم',
        'diagnostic_grippe': 'إنفلونزا',
        'diagnostic_rhume': 'نزلة برد',
        'risque_eleve': 'خطر مرتفع',
        'risque_faible': 'خطر منخفض',
        'sauvegarde': 'تم حفظ التشخيص!',
        'erreur': 'خطأ في الإدخال',
        'imprimer': '🖨️ طباعة التقرير',
        'voir_arbre': '🌳 عرض الشجرة',
        'arbre_titre': 'شجرة القرار',
        'bilan_genere': 'تم إنشاء التقرير بنجاح!',
        'fermer': 'إغلاق'
    }
}

langue_actuelle = 'fr'
def t(k): return LANGUES[langue_actuelle].get(k, k)

# ==================== HISTORIQUE ====================
FICHIER_HISTORIQUE = 'historique_diagnostics.json'

def sauvegarder_diagnostic(type_d, symptomes, resultat, proba):
    hist = charger_historique()
    hist.append({
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'type': type_d,
        'symptomes': symptomes,
        'resultat': resultat,
        'probabilite': proba
    })
    with open(FICHIER_HISTORIQUE, 'w', encoding='utf-8') as f:
        json.dump(hist, f, ensure_ascii=False, indent=2)

def charger_historique():
    if os.path.exists(FICHIER_HISTORIQUE):
        with open(FICHIER_HISTORIQUE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# ==================== MODÈLES IA ====================
X_grippe = [[1,1,1,1,1,1],[1,0,1,0,0,0],[0,1,0,1,1,0],[1,1,0,1,1,1],[0,0,1,0,0,0],
            [0,1,1,1,0,1],[1,0,0,0,1,0],[1,1,1,0,1,1],[0,0,1,1,0,0],[1,0,1,1,0,0]]
Y_grippe = [1,0,1,1,0,1,0,1,0,1]
clf_grippe = DecisionTreeClassifier(random_state=42, max_depth=5)
clf_grippe.fit(X_grippe, Y_grippe)

def creer_modele_cardiaque():
    np.random.seed(42)
    X = np.random.randn(200, 5)
    Y = ((X[:,0]>0.5) | (X[:,1]>0.7) | (X[:,2]>0.8)).astype(int)
    clf = DecisionTreeClassifier(max_depth=4, random_state=42)
    clf.fit(X, Y)
    return clf

clf_cardiaque = creer_modele_cardiaque()

# ==================== GÉNÉRATION PDF ====================
def generer_bilan_pdf(donnees):
    """Génère un bilan médical en PDF"""
    try:
        filename = f"bilan_medical_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        doc = SimpleDocTemplate(filename, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Style personnalisé
        titre_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        # Titre
        elements.append(Paragraph("🏥 BILAN MÉDICAL", titre_style))
        elements.append(Spacer(1, 0.3*inch))
        
        # Informations
        info_data = [
            ['Date:', donnees.get('date', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))],
            ['Type:', donnees.get('type', 'N/A')],
            ['Résultat:', donnees.get('resultat', 'N/A')],
            ['Probabilité:', f"{donnees.get('probabilite', 0):.1f}%"],
        ]
        
        if 'age' in donnees:
            info_data.append(['Âge:', str(donnees['age'])])
        if 'sexe' in donnees:
            info_data.append(['Sexe:', donnees['sexe']])
        
        info_table = Table(info_data, colWidths=[2*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(info_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Recommandations
        if 'recommandations' in donnees:
            elements.append(Paragraph("💡 RECOMMANDATIONS", styles['Heading2']))
            elements.append(Spacer(1, 0.2*inch))
            for rec in donnees['recommandations']:
                elements.append(Paragraph(f"• {rec}", styles['Normal']))
                elements.append(Spacer(1, 0.1*inch))
        
        doc.build(elements)
        return filename
    except Exception as e:
        print(f"Erreur PDF: {e}")
        return None

# ==================== SYSTÈME PRINCIPAL ====================
class SystemeExpert:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title(t('titre'))
        self.root.geometry("1100x750")
        self.nav_stack = []
        self.dernier_diagnostic = None  # Pour stocker le dernier diagnostic
        self.selection_langue()
        self.root.mainloop()
    
    def nettoyer(self):
        for w in self.root.winfo_children():
            w.destroy()
    
    def header(self, titre):
        f = ctk.CTkFrame(self.root, fg_color="transparent")
        f.pack(fill="x", padx=20, pady=(10,0))
        ctk.CTkButton(f, text=t('retour'), command=self.retour, width=100, height=35,
                     font=ctk.CTkFont(size=14, weight="bold"), fg_color="#95a5a6",
                     hover_color="#7f8c8d").pack(side="left")
        ctk.CTkLabel(f, text=titre, font=ctk.CTkFont(size=28, weight="bold")).pack(side="left", expand=True)
    
    def retour(self):
        if self.nav_stack:
            self.nav_stack.pop()()
        else:
            self.menu()
    
    # ==================== FENÊTRE ARBRE DE DÉCISION ====================
    def afficher_arbre_decision(self, clf, feature_names, class_names, titre):
        """Affiche l'arbre de décision dans une fenêtre TopLevel séparée"""
        # Créer une nouvelle fenêtre
        fenetre_arbre = ctk.CTkToplevel(self.root)
        fenetre_arbre.title(t('arbre_titre'))
        fenetre_arbre.geometry("1000x700")
        
        # Header avec bouton retour
        header_f = ctk.CTkFrame(fenetre_arbre, fg_color="transparent")
        header_f.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkButton(header_f, text=t('fermer'), command=fenetre_arbre.destroy,
                     width=100, height=35, font=ctk.CTkFont(size=14, weight="bold"),
                     fg_color="#e74c3c", hover_color="#c0392b").pack(side="left")
        
        ctk.CTkLabel(header_f, text=titre, 
                    font=ctk.CTkFont(size=24, weight="bold")).pack(side="left", expand=True)
        
        # Frame pour le graphique
        frame_graph = ctk.CTkFrame(fenetre_arbre)
        frame_graph.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Créer le graphique
        fig, ax = plt.subplots(figsize=(12, 7))
        tree.plot_tree(clf, filled=True, feature_names=feature_names,
                      class_names=class_names, ax=ax, fontsize=10, rounded=True)
        plt.title(titre, fontsize=16, weight='bold', pad=20)
        
        # Intégrer dans la fenêtre
        canvas = FigureCanvasTkAgg(fig, frame_graph)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both")
        
        # Garder la fenêtre au premier plan
        fenetre_arbre.lift()
        fenetre_arbre.focus_force()
    
    # ==================== SÉLECTION LANGUE ====================
    def selection_langue(self):
        global langue_actuelle
        self.nettoyer()
        f = ctk.CTkFrame(self.root)
        f.pack(expand=True, fill="both", padx=20, pady=20)
        ctk.CTkLabel(f, text="🌍 Choisissez votre langue", 
                    font=ctk.CTkFont(size=32, weight="bold")).pack(pady=40)
        
        def choisir(l):
            global langue_actuelle
            langue_actuelle = l
            self.menu()
        
        for lang, flag, color in [('fr','🇫🇷','#3498db'),('en','🇬🇧','#e74c3c'),('ar','🇹🇳','#16a085')]:
            ctk.CTkButton(f, text=f"{flag} {lang.upper()}", command=lambda l=lang: choisir(l),
                         width=250, height=60, font=ctk.CTkFont(size=18, weight="bold"),
                         fg_color=color).pack(pady=10)
    
    # ==================== MENU ====================
    def menu(self):
        self.nettoyer()
        self.nav_stack = []
        f = ctk.CTkFrame(self.root)
        f.pack(expand=True, fill="both", padx=20, pady=20)
        
        ctk.CTkLabel(f, text=t('titre'), font=ctk.CTkFont(size=36, weight="bold")).pack(pady=30)
        
        fb = ctk.CTkFrame(f, fg_color="transparent")
        fb.pack(expand=True)
        
        for txt, col, cmd, r, c in [(t('grippe'),'#3498db',self.grippe,0,0),
                                     (t('cardiaque'),'#e74c3c',self.cardiaque,0,1),
                                     (t('historique'),'#16a085',self.historique,1,0),
                                     (t('stats'),'#f39c12',self.statistiques,1,1)]:
            ctk.CTkButton(fb, text=txt, command=lambda c=cmd:[self.nav_stack.append(self.menu),c()],
                         width=240, height=100, font=ctk.CTkFont(size=18, weight="bold"),
                         fg_color=col).grid(row=r, column=c, padx=15, pady=15)
        
        fb2 = ctk.CTkFrame(f, fg_color="transparent")
        fb2.pack(side="bottom", pady=20)
        ctk.CTkButton(fb2, text="🌐 Langue", command=self.selection_langue, width=130,
                     fg_color="#95a5a6").pack(side="left", padx=5)
        ctk.CTkButton(fb2, text="🎨 Thème", command=self.chg_theme, width=130,
                     fg_color="#95a5a6").pack(side="left", padx=5)
        ctk.CTkButton(fb2, text=t('quitter'), command=self.root.quit, width=130,
                     fg_color="#e74c3c").pack(side="left", padx=5)
    
    def chg_theme(self):
        mode = "light" if ctk.get_appearance_mode()=="Dark" else "dark"
        ctk.set_appearance_mode(mode)
    
    # ==================== GRIPPE ====================
    def grippe(self):
        self.nettoyer()
        self.header("🤒 " + t('grippe'))
        
        fs = ctk.CTkScrollableFrame(self.root)
        fs.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Infos patient
        fp = ctk.CTkFrame(fs)
        fp.pack(fill="x", pady=10)
        ctk.CTkLabel(fp, text=t('patient'), font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
        
        fi = ctk.CTkFrame(fp, fg_color="transparent")
        fi.pack(pady=5)
        ctk.CTkLabel(fi, text=t('age')+":").grid(row=0, column=0, padx=10)
        age_e = ctk.CTkEntry(fi, width=100)
        age_e.grid(row=0, column=1, padx=10)
        ctk.CTkLabel(fi, text=t('sexe')+":").grid(row=0, column=2, padx=10)
        sexe_v = ctk.StringVar(value=t('homme'))
        ctk.CTkOptionMenu(fi, variable=sexe_v, values=[t('homme'),t('femme')], width=120).grid(row=0, column=3)
        
        # Symptômes
        fsy = ctk.CTkFrame(fs)
        fsy.pack(fill="x", pady=10)
        ctk.CTkLabel(fsy, text=t('symptomes'), font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
        
        vars_s = {}
        for s in ['fievre','fatigue','toux','courbatures','maux_tete','frissons']:
            vars_s[s] = ctk.IntVar()
            ctk.CTkCheckBox(fsy, text=t(s), variable=vars_s[s], 
                           font=ctk.CTkFont(size=14)).pack(anchor="w", padx=20, pady=3)
        
        # Résultat
        fr = ctk.CTkFrame(fs)
        fr.pack(fill="both", expand=True, pady=10)
        
        lbl_res = ctk.CTkLabel(fr, text="", font=ctk.CTkFont(size=22, weight="bold"))
        lbl_res.pack(pady=10)
        
        prog = ctk.CTkProgressBar(fr, width=400, height=25)
        prog.pack(pady=5)
        prog.set(0)
        
        lbl_prob = ctk.CTkLabel(fr, text="", font=ctk.CTkFont(size=16))
        lbl_prob.pack(pady=5)
        
        txt_rec = ctk.CTkTextbox(fr, height=150, font=ctk.CTkFont(size=13))
        txt_rec.pack(fill="both", expand=True, padx=10, pady=10)
        
        def diagnostiquer():
            try:
                age = int(age_e.get())
                if age<0 or age>120: raise ValueError
                
                symp = [vars_s[s].get() for s in ['fievre','fatigue','toux','courbatures','maux_tete','frissons']]
                pred = clf_grippe.predict([symp])[0]
                proba = clf_grippe.predict_proba([symp])[0]
                
                diag = t('diagnostic_grippe') if pred==1 else t('diagnostic_rhume')
                p = proba[1]*100 if pred==1 else proba[0]*100
                
                lbl_res.configure(text=f"{t('resultat')}: {diag}",
                                 text_color="#e74c3c" if pred==1 else "#3498db")
                prog.set(p/100)
                lbl_prob.configure(text=f"{t('probabilite')}: {p:.1f}%")
                
                recs = ["🛏️ Repos complet 5-7j","💊 Paracétamol","💧 Hydratation 2L/j",
                       "🏥 Consulter si >39°C","😷 Port du masque"] if pred==1 else \
                       ["🛏️ Repos modéré","💧 Hydratation","🍵 Boissons chaudes",
                        "🌡️ Surveiller symptômes","🏥 Consulter si aggravation"]
                
                txt_rec.delete("1.0", "end")
                txt_rec.insert("1.0", f"💡 {t('recommandations')}:\n\n" + "\n".join(recs))
                
                # Sauvegarder le diagnostic pour impression
                self.dernier_diagnostic = {
                    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'type': 'Grippe/Rhume',
                    'resultat': diag,
                    'probabilite': p,
                    'age': age,
                    'sexe': sexe_v.get(),
                    'recommandations': recs
                }
                
                sauvegarder_diagnostic('Grippe/Rhume', symp, diag, p)
                messagebox.showinfo("✅", t('sauvegarde'))
                
            except:
                messagebox.showerror(t('erreur'), t('erreur'))
        
        def voir_arbre():
            self.afficher_arbre_decision(
                clf_grippe,
                ['Fièvre','Fatigue','Toux','Courbatures','Maux tête','Frissons'],
                ['Rhume','Grippe'],
                "🌳 Arbre de Décision - Grippe/Rhume"
            )
        
        def imprimer_bilan():
            if self.dernier_diagnostic:
                filename = generer_bilan_pdf(self.dernier_diagnostic)
                if filename:
                    messagebox.showinfo("✅", f"{t('bilan_genere')}\n{filename}")
                else:
                    messagebox.showerror(t('erreur'), "Erreur génération PDF")
            else:
                messagebox.showwarning("⚠️", "Veuillez d'abord effectuer un diagnostic")
        
        fb = ctk.CTkFrame(fs, fg_color="transparent")
        fb.pack(pady=15)
        ctk.CTkButton(fb, text=t('diagnostiquer'), command=diagnostiquer, width=180, height=45,
                     font=ctk.CTkFont(size=15, weight="bold"), fg_color="#27ae60").pack(side="left", padx=5)
        ctk.CTkButton(fb, text=t('voir_arbre'), command=voir_arbre, width=150, height=45,
                     fg_color="#9b59b6").pack(side="left", padx=5)
        ctk.CTkButton(fb, text=t('imprimer'), command=imprimer_bilan, width=180, height=45,
                     fg_color="#e67e22").pack(side="left", padx=5)
    
    # ==================== CARDIAQUE ====================
    def cardiaque(self):
        self.nettoyer()
        self.header("❤️ " + t('cardiaque'))
        
        fs = ctk.CTkScrollableFrame(self.root)
        fs.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Infos patient
        fp = ctk.CTkFrame(fs)
        fp.pack(fill="x", pady=10)
        ctk.CTkLabel(fp, text=t('patient'), font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
        
        fi = ctk.CTkFrame(fp, fg_color="transparent")
        fi.pack(pady=5)
        
        entries = {}
        for i, (k, lbl) in enumerate([('age',t('age')),('tension',t('tension')),
                                       ('chol',t('cholesterol')),('freq',t('freq_card')),
                                       ('glyc',t('glycemie'))]):
            ctk.CTkLabel(fi, text=lbl+":").grid(row=i//2, column=(i%2)*2, padx=10, pady=5)
            entries[k] = ctk.CTkEntry(fi, width=150)
            entries[k].grid(row=i//2, column=(i%2)*2+1, padx=10, pady=5)
        
        # Symptômes
        fsy = ctk.CTkFrame(fs)
        fsy.pack(fill="x", pady=10)
        ctk.CTkLabel(fsy, text=t('symptomes'), font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
        
        douleur_v = ctk.IntVar()
        ctk.CTkCheckBox(fsy, text=t('douleur_thor'), variable=douleur_v,
                       font=ctk.CTkFont(size=14)).pack(anchor="w", padx=20, pady=5)
        
        # Résultat
        fr = ctk.CTkFrame(fs)
        fr.pack(fill="both", expand=True, pady=10)
        
        lbl_res = ctk.CTkLabel(fr, text="", font=ctk.CTkFont(size=22, weight="bold"))
        lbl_res.pack(pady=10)
        
        prog = ctk.CTkProgressBar(fr, width=400, height=25)
        prog.pack(pady=5)
        prog.set(0)
        
        lbl_prob = ctk.CTkLabel(fr, text="", font=ctk.CTkFont(size=16))
        lbl_prob.pack(pady=5)
        
        txt_rec = ctk.CTkTextbox(fr, height=150, font=ctk.CTkFont(size=13))
        txt_rec.pack(fill="both", expand=True, padx=10, pady=10)
        
        def diagnostiquer():
            try:
                age = float(entries['age'].get())
                tension = float(entries['tension'].get())
                chol = float(entries['chol'].get())
                freq = float(entries['freq'].get())
                glyc = float(entries['glyc'].get())
                
                # Normalisation simple
                X_test = [(age-50)/20, (tension-120)/30, (chol-200)/50, 
                         (freq-75)/25, (glyc-100)/30]
                
                pred = clf_cardiaque.predict([X_test])[0]
                proba = clf_cardiaque.predict_proba([X_test])[0]
                p = proba[1]*100 if pred==1 else proba[0]*100
                
                diag = t('risque_eleve') if pred==1 else t('risque_faible')
                
                lbl_res.configure(text=f"{t('resultat')}: {diag}",
                                 text_color="#e74c3c" if pred==1 else "#27ae60")
                prog.set(p/100)
                lbl_prob.configure(text=f"{t('probabilite')}: {p:.1f}%")
                
                recs = ["🏥 Consultation cardiaque URGENTE","💊 Suivre traitement",
                       "🚶 Activité physique modérée","🥗 Régime équilibré",
                       "📊 Surveillance régulière"] if pred==1 else \
                       ["✅ Bonnes habitudes","🏃 Exercice 30min/j","🥗 Alimentation saine",
                        "📊 Bilan annuel","❤️ Surveiller santé"]
                
                txt_rec.delete("1.0", "end")
                txt_rec.insert("1.0", f"💡 {t('recommandations')}:\n\n" + "\n".join(recs))
                
                # Sauvegarder le diagnostic pour impression
                self.dernier_diagnostic = {
                    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'type': 'Cardiaque',
                    'resultat': diag,
                    'probabilite': p,
                    'age': int(age),
                    'tension': tension,
                    'cholesterol': chol,
                    'frequence': freq,
                    'glycemie': glyc,
                    'recommandations': recs
                }
                
                sauvegarder_diagnostic('Cardiaque', {'age':age,'tension':tension}, diag, p)
                messagebox.showinfo("✅", t('sauvegarde'))
                
            except:
                messagebox.showerror(t('erreur'), t('erreur'))
        
        def voir_arbre():
            self.afficher_arbre_decision(
                clf_cardiaque,
                ['Âge','Tension','Cholestérol','Fréq. Card.','Glycémie'],
                ['Risque Faible','Risque Élevé'],
                "🌳 Arbre de Décision - Diagnostic Cardiaque"
            )
        
        def imprimer_bilan():
            if self.dernier_diagnostic:
                filename = generer_bilan_pdf(self.dernier_diagnostic)
                if filename:
                    messagebox.showinfo("✅", f"{t('bilan_genere')}\n{filename}")
                else:
                    messagebox.showerror(t('erreur'), "Erreur génération PDF")
            else:
                messagebox.showwarning("⚠️", "Veuillez d'abord effectuer un diagnostic")
        
        fb = ctk.CTkFrame(fs, fg_color="transparent")
        fb.pack(pady=15)
        ctk.CTkButton(fb, text=t('diagnostiquer'), command=diagnostiquer, width=180, height=45,
                     font=ctk.CTkFont(size=15, weight="bold"), fg_color="#e74c3c").pack(side="left", padx=5)
        ctk.CTkButton(fb, text=t('voir_arbre'), command=voir_arbre, width=150, height=45,
                     fg_color="#9b59b6").pack(side="left", padx=5)
        ctk.CTkButton(fb, text=t('imprimer'), command=imprimer_bilan, width=180, height=45,
                     fg_color="#e67e22").pack(side="left", padx=5)
    
    # ==================== HISTORIQUE ====================
    def historique(self):
        self.nettoyer()
        self.header("📊 " + t('historique'))
        
        fs = ctk.CTkScrollableFrame(self.root)
        fs.pack(expand=True, fill="both", padx=20, pady=20)
        
        hist = charger_historique()
        
        if not hist:
            ctk.CTkLabel(fs, text="Aucun diagnostic", font=ctk.CTkFont(size=16)).pack(pady=50)
        else:
            for i, d in enumerate(reversed(hist[-20:])):
                f = ctk.CTkFrame(fs)
                f.pack(fill="x", pady=5, padx=10)
                
                couleur = "#e74c3c" if 'Grippe' in d['resultat'] or 'Élevé' in d['resultat'] else "#27ae60"
                
                ctk.CTkLabel(f, text=f"📅 {d['date']}", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=10, pady=2)
                ctk.CTkLabel(f, text=f"📋 {d['type']} → {d['resultat']}", 
                            font=ctk.CTkFont(size=14, weight="bold"),
                            text_color=couleur).pack(anchor="w", padx=10, pady=2)
                ctk.CTkLabel(f, text=f"📊 Probabilité: {d['probabilite']:.1f}%",
                            font=ctk.CTkFont(size=12)).pack(anchor="w", padx=10, pady=2)
    
    # ==================== STATISTIQUES ====================
    def statistiques(self):
        self.nettoyer()
        self.header("📈 " + t('stats'))
        
        hist = charger_historique()
        
        if not hist:
            ctk.CTkLabel(self.root, text="Aucune donnée", 
                        font=ctk.CTkFont(size=16)).pack(expand=True)
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Types de diagnostics
        types = {}
        for d in hist:
            types[d['type']] = types.get(d['type'], 0) + 1
        ax1.pie(types.values(), labels=types.keys(), autopct='%1.1f%%', startangle=90)
        ax1.set_title("Répartition par type", fontsize=14, weight='bold')
        
        # Résultats
        resultats = {}
        for d in hist:
            resultats[d['resultat']] = resultats.get(d['resultat'], 0) + 1
        ax2.bar(resultats.keys(), resultats.values(), color=['#e74c3c','#3498db','#27ae60','#f39c12'])
        ax2.set_title("Répartition des résultats", fontsize=14, weight='bold')
        ax2.tick_params(axis='x', rotation=15)
        
        plt.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, self.root)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both", padx=20, pady=20)

if __name__ == "__main__":
    SystemeExpert()