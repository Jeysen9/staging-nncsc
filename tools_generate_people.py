from pathlib import Path
from html import escape
root = Path(__file__).parent
profiles = [
 ('PROF. ATTLEE M. GAMUNDANI','Blue Team Co-Lead','Provides administrative guidance and assists with competition rules and documentation.','2025/11/ProfAMG.png'),
 ('PROF. FUNGAI BHUNU SHAVA','Blue Team Co-Lead','Supports competition coordination, documentation and official guidance.','2025/11/FungaiBhunu1-1.png'),
 ('PROF. MERCY CHITAURO','Gold Team Co-Lead / NNCSC Co-Chairperson','Oversees event planning, communications, budgets and sponsorship.','2025/10/Mercy_Chitauro-1.png'),
 ('DR. GABRIEL NHINDA','Gold Team Co-Lead / NNCSC Co-Chairperson','Helps manage the event and related operations.','2025/10/Gabriel_Nhinda-2.png'),
 ('MR. JULIUS SILAA','Yellow Team Co-Lead','Supports logistics and event services.','2025/10/Julius_Silaa.png'),
 ('MR. ISSAC NHAMU','Orange Team Lead','Coordinates the evaluation of simulated service requests and user needs.',None),
 ('MR. EDWARD NEPOLO','Purple Team Co-Lead','Helps promote the event and develop awareness initiatives.',None),
 ('MS. RACHEL MANYASHA','Purple Team Co-Lead','Supports marketing and public engagement.',None),
 ('CHIEF INSP. P. N. NGITAMUKA','Green Team Lead','Coordinates observation, evaluation and scoring.',None),
 ('MR. JACO CLOETE','Green Team Co-Lead','Supports judges and competition scoring.',None),
 ('SENIOR INSP. G. PAXULA','Green Team Co-Lead','Assists with evaluation and compliance oversight.',None),
 ('MR. CHANCARD MABOLOU','Red Team Lead','Develops realistic defensive learning scenarios.',None),
 ('MR. RUAN KOTZE','Red Team Co-Lead','Plans controlled attack scenarios and technical challenges.',None),
 ('MR. JOHANN VAN ROOYEN','Red Team Co-Lead','Contributes to controlled attack simulation and learning.',None),
 ('MR. SHADREK CHITAURO','Silver Team Lead','Leads the technical infrastructure and environment support.','2025/10/Shadrek_Chitauro.png'),
 ('MR. ARNO DELPORT','Silver Team Co-Lead','Supports competition networking and infrastructure.',None),
 ('MS. VIKTORIA SHAKELA','Silver Team Co-Lead','Supports infrastructure and practical event logistics.',None),
 ('MR. FRANS HERLE','Silver Team Co-Lead','Assists with workstations, systems and competition infrastructure.',None),
]
parts=['<section class="page-hero"><div class="container"><div class="eyebrow">STAKEHOLDERS</div><h1>Stakeholders</h1></div></section>', '<section class="section section-muted"><div class="container"><div class="section-intro"><span class="section-overline">Meet the team</span><h2>The dedicated individuals driving the Namibia National Cyber Security Competition forward</h2></div><div class="profile-grid">']
for name,role,desc,pic in profiles:
    image = 'https://nncsc.net/wp-content/uploads/' + pic if pic else '{{BASE}}assets/images/image-fallback.svg'
    parts.append(f'<article class="profile-card"><div class="profile-image"><img loading="lazy" src="{image}" data-fallback="{{{{BASE}}}}assets/images/image-fallback.svg" alt="Portrait area for {escape(name)}"></div><h3>{escape(name)}</h3><p class="role">{escape(role)}</p><p>{escape(desc)}</p></article>')
parts.append('</div></div></section>')
(root/'src/pages/team-members.html').write_text('\n'.join(parts),encoding='utf8')
print('Profiles written:',len(profiles))
