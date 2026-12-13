# Uygulama sayfaları için bilimsel kaynaklar: slug -> [(ad, url)]
# Blog yazılarında açılıp okunmuş kaynaklardan ve resmi kuruluş sayfalarından seçildi.
AAD_BTX = ('American Academy of Dermatology (AAD). Botulinum toxin therapy: FAQs', 'https://www.aad.org/public/cosmetic/wrinkles/botulinum-toxin-faqs')
FDA_BTX = ('U.S. Food and Drug Administration (FDA). BOTOX Cosmetic (onabotulinumtoxinA) ürün bilgisi, 2018', 'https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/103000s5306lbl.pdf')
FDA_DOLGU = ('U.S. Food and Drug Administration (FDA). Dermal Fillers (Soft Tissue Fillers)', 'https://www.fda.gov/medical-devices/cosmetic-devices/dermal-fillers-soft-tissue-fillers')
MURRAY_DT = ('Murray G. ve ark. Guideline for the Management of Hyaluronic Acid Filler-induced Vascular Occlusion. J Clin Aesthet Dermatol, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8211329/')
URDIALES = ('Urdiales-Gálvez F. ve ark. Treatment of Soft Tissue Filler Complications: Expert Consensus Recommendations. Aesthetic Plast Surg, 2018', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5840246/')
SUNDARAM = ('Sundaram H. ve ark. Global Aesthetics Consensus: Hyaluronic Acid Fillers and Botulinum Toxin Type A. Plast Reconstr Surg, 2016', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5242215/')
KAPOOR = ('Kapoor KM. ve ark. Treating Aging Changes of Facial Anatomical Layers with Hyaluronic Acid Fillers. Clin Cosmet Investig Dermatol, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8405095/')
GUNES = ('Lee KWA. ve ark. Importance of Using Sunscreen After Light or Laser Facial Treatment: A Literature Review. Life (Basel), 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12471997/')
AAD_PEEL = ('American Academy of Dermatology (AAD). Chemical peels: FAQs', 'https://www.aad.org/public/cosmetic/younger-looking/chemical-peels-FAQs')
KAYNAK = {
 'botoks': [AAD_BTX, FDA_BTX,
   ('De Boulle K. ve ark. OnabotulinumtoxinA Treatment for Moderate to Severe Forehead Lines: A Review. Plast Reconstr Surg Glob Open, 2020', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7253259/'),
   ('Witmanowski H, Błochowiak K. The whole truth about botulinum toxin – a review. Postępy Dermatologii i Alergologii, 2020', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7874868'),
   ('CDC Health Advisory. Adverse Effects Linked to Counterfeit or Mishandled Botulinum Toxin Injections, 2024', 'https://www.cdc.gov/han/2024/han00507.html')],
 'masseter-botoksu': [
   ('Ferrillo M. ve ark. The Role of Botulinum Toxin for Masseter Muscle Hypertrophy: A Comprehensive Review. Toxins (Basel), 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11860558/'),
   ('Coelho MS. ve ark. Botulinum Toxin for Bruxism: An Overview. Toxins (Basel), 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12115368/'),
   ('Mayo Clinic. Teeth grinding (bruxism): Symptoms and causes', 'https://www.mayoclinic.org/diseases-conditions/bruxism/symptoms-causes/syc-20356095')],
 'terleme-botoksu': [
   ('American Academy of Dermatology (AAD). Hyperhidrosis: Diagnosis and treatment', 'https://www.aad.org/public/diseases/a-z/hyperhidrosis-treatment'),
   ('Lowe N. ve ark. Treatment of hyperhidrosis with Botox (onabotulinumtoxinA): Development, insights, and impact. Medicine (Baltimore), 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10374185/'),
   ('Lakraj AD. ve ark. Hyperhidrosis: Anatomy, Pathophysiology and Treatment with Emphasis on the Role of Botulinum Toxins. Toxins (Basel), 2013', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3705293')],
 'dolgu': [FDA_DOLGU,
   ('U.S. Food and Drug Administration (FDA). Dermal Filler Do\'s and Don\'ts for Wrinkles, Lips and More', 'https://www.fda.gov/consumers/consumer-updates/dermal-filler-dos-and-donts-wrinkles-lips-and-more'),
   SUNDARAM, MURRAY_DT, URDIALES],
 'goz-alti-isik-dolgusu': [
   ('Liew S. ve ark. Lower Eyelid Dark Circles (Tear Trough and Lid-Cheek Junction): A Stepwise Assessment Framework. Aesthet Surg J, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11177555/'),
   ('Diwan Z. ve ark. A Prospective Study on Safety, Complications and Satisfaction Analysis for Tear Trough Rejuvenation Using Hyaluronic Acid Dermal Fillers', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7209844/'),
   ('Siperstein R. Infraorbital Hyaluronic Acid Filler: Common Aesthetic Side Effects With Treatment and Prevention Options. Aesthet Surg J Open Forum, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8982019/'),
   MURRAY_DT],
 'ameliyatsiz-burun-estetigi': [
   ('Al-Taie DS. ve ark. Non-surgical Rhinoplasty (NSR): A Systematic Review of Its Techniques, Outcomes, and Patient Satisfaction. Cureus, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10792339/'),
   ('Ma Y. ve ark. Advances of Hyaluronic Acid Nasal Injection Techniques and Complications: A Systematic Review. Aesthetic Plast Surg, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12738657/'),
   ('Kato JM, Matayoshi S. Visual loss after aesthetic facial filler injection: a literature review on an ophthalmologic issue. Arq Bras Oftalmol, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11826751/'),
   MURRAY_DT],
 'sivi-yuz-germe': [
   ('Akinbiyi T. ve ark. Better Results in Facial Rejuvenation with Fillers. Plast Reconstr Surg Glob Open, 2020', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7647625/'),
   ('Li K. ve ark. Application of Nonsurgical Modalities in Improving Facial Aging. Int J Dent, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8894069/'),
   KAPOOR, SUNDARAM, FDA_DOLGU,
   ('Alam M. ve ark. Rates of Vascular Occlusion Associated With Using Needles vs Cannulas for Filler Injection. JAMA Dermatol, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7774041/')],
 'genclik-asisi': [
   ('Ghatge AS, Ghatge SB. The Effectiveness of Injectable Hyaluronic Acid in the Improvement of the Facial Skin Quality: A Systematic Review. Clin Cosmet Investig Dermatol, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10082573/'),
   FDA_DOLGU, URDIALES],
 'somon-dna': [
   ('Lampridou S. ve ark. The Effectiveness of Polynucleotides in Esthetic Medicine: A Systematic Review. J Cosmet Dermatol, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11845969/'),
   ('Kim ST. Comparison of Polynucleotide and Polydeoxyribonucleotide in Dermatology. Pharmaceutics, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12388916/'),
   ('Squadrito F. ve ark. Pharmacological Activity and Clinical Use of PDRN. Frontiers in Pharmacology, 2017', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5405115'),
   ('EyeWiki (American Academy of Ophthalmology). Periorbital Polynucleotide Injections', 'https://eyewiki.aao.org/Periorbital_Polynucleotide_Injections')],
 'kolajen-asisi': [
   ('Signori R. ve ark. Efficacy and Safety of Poly-l-Lactic Acid in Facial Aesthetics: A Systematic Review. Polymers, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11435306/'),
   ('Aguilera SB. ve ark. The Role of Calcium Hydroxylapatite (Radiesse) as a Regenerative Aesthetic Treatment: A Narrative Review. Aesthet Surg J, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11025388/'),
   ('Corduff N, Goldie K. The Immunologic Spectrum of Biostimulators and Its Clinical Importance. Plast Reconstr Surg Glob Open, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12323983/'),
   FDA_DOLGU],
 'eksozom': [
   ('Shah M. ve ark. Exosomes for Aesthetic Dermatology: A Comprehensive Literature Review and Update. J Cosmet Dermatol, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11704993/'),
   ('U.S. Food and Drug Administration. Public Safety Notification on Exosome Products, 2019', 'https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/public-safety-notification-exosome-products'),
   ('Welsh JA. ve ark. Minimal information for studies of extracellular vesicles (MISEV2023). J Extracell Vesicles, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10850029/'),
   ('Health Canada. Final notice: Classification of topical products containing human exosomes, extracellular vesicles and cell-conditioned media, 2026', 'https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/announcements/final-notice-classification-topical-products-human-exosomes-extracellular-vesicles-cell.html')],
 'mezoterapi': [
   ('Tang Z. ve ark. Current application of mesotherapy in pattern hair loss: A systematic review. J Cosmet Dermatol, 2022', 'https://pubmed.ncbi.nlm.nih.gov/35253335/'),
   ('Aledani EM. ve ark. Mesotherapy as a Promising Alternative to Minoxidil for Androgenetic Alopecia: A Systematic Review. Cureus, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11152360/'),
   ('Ghatge AS, Ghatge SB. The Effectiveness of Injectable Hyaluronic Acid in the Improvement of the Facial Skin Quality: A Systematic Review. Clin Cosmet Investig Dermatol, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10082573/'),
   ('American Academy of Dermatology (AAD). Hair loss: Diagnosis and treatment', 'https://www.aad.org/public/diseases/hair-loss/treatment/diagnosis-treat')],
 'prp': [
   ('Xiao H. ve ark. Platelet-Rich Plasma in Facial Rejuvenation: A Systematic Appraisal of the Available Clinical Evidence. Clin Cosmet Investig Dermatol, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8606573/'),
   ('Phoebe LKW. ve ark. Use of platelet rich plasma for skin rejuvenation. Skin Res Technol, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11035968/'),
   ('Neiva-Sousa M. ve ark. Does Platelet-Rich Plasma Promote Facial Rejuvenation? J Cutan Aesthet Surg, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10833488/'),
   ('Li M. ve ark. Effectiveness of Platelet-Rich Plasma in the Treatment of Androgenic Alopecia: A Meta-Analysis. Aesthetic Plast Surg, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10980625')],
 'cene-alti-yag-eritme': [
   ('Efficacy, safety, and potential industry bias in using deoxycholic acid for submental fat reduction: A systematic review and meta-analysis. Clinics (São Paulo), 2023', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10570630/'),
   ('Shridharani SM, Kennedy ML. Management of Serious Adverse Events Following Deoxycholic Acid Injection for Submental and Jowl Fat Reduction: A Systematic Review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11381091'),
   ('Lipolytic agents for submental fat reduction: Review. Skin Res Technol, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10831194/')],
 'kimyasal-peeling': [AAD_PEEL,
   ('Castillo DE, Keri JE. Chemical peels in the treatment of acne: patient selection and perspectives. Clin Cosmet Investig Dermatol, 2018', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6053170/'),
   ('Cassiano DP. ve ark. Update on Melasma—Part II: Treatment. Dermatol Ther, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9464276/'),
   ('Spring LK. ve ark. Isotretinoin and Timing of Procedural Interventions: A Systematic Review With Consensus Recommendations. JAMA Dermatol, 2017', 'https://jamanetwork.com/journals/jamadermatology/fullarticle/2632046')],
 'dermapen': [
   ('Sitohang IBS. ve ark. Microneedling in the treatment of atrophic scars: A systematic review of randomised controlled trials. Int Wound J, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8450803/'),
   ('American Academy of Dermatology (AAD). Microneedling: Is it right for you?', 'https://www.aad.org/public/cosmetic/scars-stretch-marks/microneedling-fade-scars'),
   ('Tam C. ve ark. A Comprehensive Review of Non-Energy-Based Treatments for Atrophic Acne Scarring. Clin Cosmet Investig Dermatol, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8963193/')],
 'medikal-cilt-bakimi': [AAD_PEEL,
   ('American Academy of Dermatology (AAD). How to apply sunscreen', 'https://www.aad.org/public/diseases/skin-cancer/prevent/sunscreen-apply'),
   ('American College of Physicians. Daily sunscreen use slows skin aging, even in middle-age (Annals of Internal Medicine), 2013', 'https://www.acponline.org/acp-newsroom/daily-sunscreen-use-slows-skin-aging-even-in-middle-age'),
   GUNES],
 'lazer': [
   ('American Academy of Dermatology (AAD). Laser hair removal: FAQs', 'https://www.aad.org/public/cosmetic/hair-removal/laser-hair-removal-FAQs'),
   ('Mayo Clinic. Laser hair removal', 'https://www.mayoclinic.org/tests-procedures/laser-hair-removal/about/pac-20394555'),
   GUNES,
   ('Cassiano DP. ve ark. Update on Melasma—Part II: Treatment. Dermatol Ther, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9464276/')],
 'hifu': [
   ('Contini M. ve ark. A Systematic Review of the Efficacy of Microfocused Ultrasound for Facial Skin Tightening. Int J Environ Res Public Health, 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9861614/'),
   ('Li K. ve ark. Application of Nonsurgical Modalities in Improving Facial Aging. Int J Dent, 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8894069/')],
 'radyofrekans': [
   ('Dayan E. ve ark. The Use of Radiofrequency in Aesthetic Surgery. Plast Reconstr Surg Glob Open, 2020', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7489578/'),
   ('Shauly O. ve ark. Radiofrequency Microneedling: Technology, Devices, and Indications in the Modern Plastic Surgery Practice. Aesthet Surg J Open Forum, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11181949/'),
   ('Navyadevi U. ve ark. Efficacy and safety of microneedling radiofrequency in acne scars. J Cutan Aesthet Surg, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11619162/')],
 'ip-aski': [
   ('Tong LX, Rieder EA. Thread-Lifts: A Double-Edged Suture? A Comprehensive Review of the Literature. Dermatol Surg, 2019', 'https://pubmed.ncbi.nlm.nih.gov/30893160/'),
   ('Hong GW. ve ark. Thread Lifting Materials: A Review of Its Difference in Terms of Technical and Mechanical Perspective. Clin Cosmet Investig Dermatol, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11086642'),
   ('Wang CK. Complications of thread lift about skin dimpling and thread extrusion. Dermatol Ther, 2020', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7507174/')],
}
KAYNAK['dudak-dolgusu'] = KAYNAK['dolgu']
KAYNAK['cene-dolgusu'] = KAYNAK['dolgu']
