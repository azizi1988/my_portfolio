from django.core.management.base import BaseCommand
from django.utils import timezone
from portfolio.models import Technology, Skill, Project

class Command(BaseCommand):
    help = 'Charge les données initiales pour le portfolio'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 Début du chargement des données...'))
        
        # ========== 1. Création des Technologies ==========
        self.stdout.write('\n📦 Création des technologies...')
        
        techs = {}
        tech_data = [
            ('Python', 'بايثون', 'fab fa-python', 'backend'),
            ('Django', 'جانغو', 'fab fa-python', 'backend'),
            ('Lazarus', 'لازاروس', 'fas fa-code', 'backend'),
            ('PostgreSQL', 'بوستغريSQL', 'fas fa-database', 'database'),
            ('SQL', 'SQL', 'fas fa-database', 'database'),
            ('JavaScript', 'جافا سكريبت', 'fab fa-js', 'frontend'),
            ('Bootstrap', 'بوتستراب', 'fab fa-bootstrap', 'frontend'),
            ('Linux', 'لينكس', 'fab fa-linux', 'devops'),
            ('Git', 'جيت', 'fab fa-git-alt', 'devops'),
        ]
        
        for name, name_ar, icon, category in tech_data:
            tech, created = Technology.objects.get_or_create(
                name=name,
                defaults={
                    'name_ar': name_ar,
                    'icon': icon,
                    'category': category
                }
            )
            techs[name] = tech
            if created:
                self.stdout.write(f'  ✓ Technologie créée: {name}')
            else:
                self.stdout.write(f'  ○ Technologie existante: {name}')
        
        # ========== 2. Création des Compétences ==========
        self.stdout.write('\n📚 Création des compétences...')
        
        skill_data = [
            ('Python', 'بايثون', 95, 'fab fa-python', 'backend', 1),
            ('Django', 'جانغو', 90, 'fab fa-python', 'backend', 2),
            ('Lazarus / Object Pascal', 'لازاروس / باسكال', 85, 'fas fa-code', 'backend', 3),
            ('PostgreSQL', 'بوستغريSQL', 90, 'fas fa-database', 'database', 4),
            ('SQL Avancé', 'SQL متقدم', 88, 'fas fa-database', 'database', 5),
            ('JavaScript', 'جافا سكريبت', 75, 'fab fa-js', 'frontend', 6),
            ('HTML/CSS', 'HTML/CSS', 80, 'fab fa-html5', 'frontend', 7),
            ('Linux Server', 'خادم لينكس', 85, 'fab fa-linux', 'tools', 8),
            ('Git & CI/CD', 'جيت', 80, 'fab fa-git-alt', 'tools', 9),
            ('Gestion de projet', 'إدارة المشاريع', 85, 'fas fa-tasks', 'soft', 10),
            ('Analyse fonctionnelle', 'تحليل وظيفي', 90, 'fas fa-chart-line', 'soft', 11),
        ]
        
        for name, name_ar, level, icon, category, order in skill_data:
            skill, created = Skill.objects.get_or_create(
                name=name,
                defaults={
                    'name_ar': name_ar,
                    'level': level,
                    'icon': icon,
                    'category': category,
                    'order': order
                }
            )
            if created:
                self.stdout.write(f'  ✓ Compétence créée: {name}')
            else:
                self.stdout.write(f'  ○ Compétence existante: {name}')
        
        # ========== 3. Création des Projets ==========
        self.stdout.write('\n💼 Création des projets...')
        
        projects_data = [
            {
                'title': "GMAO Industrielle - Système de Gestion de Maintenance Assistée par Ordinateur",
                'title_ar': "نظام إدارة الصيانة بمساعدة الحاسوب - GMAO",
                'subtitle': "Solution complète pour la gestion de la maintenance industrielle",
                'subtitle_ar': "حل متكامل لإدارة الصيانة الصناعية",
                'description': """
                    <p>La GMAO (Gestion de Maintenance Assistée par Ordinateur) est une solution logicielle complète conçue pour optimiser la gestion de la maintenance dans les environnements industriels. Cette application permet de centraliser toutes les informations relatives aux équipements, d'organiser les interventions de maintenance et de suivre les performances en temps réel.</p>
                    <p>Développée avec Lazarus et PostgreSQL, cette solution offre une interface intuitive et des fonctionnalités avancées pour répondre aux besoins des services de maintenance. Elle permet une réduction significative des temps d'arrêt et une meilleure traçabilité des interventions.</p>
                """,
                'description_ar': """
                    <p>نظام إدارة الصيانة بمساعدة الحاسوب هو حل برمجي متكامل مصمم لتحسين إدارة الصيانة في البيئات الصناعية. يسمح هذا التطبيق بمركزية جميع المعلومات المتعلقة بالمعدات، وتنظيم عمليات الصيانة، ومتابعة الأداء في الوقت الفعلي.</p>
                    <p>تم تطويره باستخدام لازاروس و PostgreSQL، ويقدم هذا الحل واجهة بديهية ووظائف متقدمة لتلبية احتياجات أقسام الصيانة. يساهم في تقليل وقت التوقف بشكل كبير وتحسين تتبع العمليات.</p>
                """,
                'objective': """
                    <p><strong>Objectif principal :</strong> Optimiser la gestion de la maintenance industrielle pour réduire les temps d'arrêt et augmenter la productivité.</p>
                    <p><strong>Solutions apportées :</strong></p>
                    <ul>
                        <li>Centralisation des données équipements</li>
                        <li>Planification automatique des maintenances préventives</li>
                        <li>Suivi en temps réel des interventions</li>
                        <li>Génération de rapports et KPIs</li>
                    </ul>
                """,
                'objective_ar': """
                    <p><strong>الهدف الرئيسي:</strong> تحسين إدارة الصيانة الصناعية لتقليل وقت التوقف وزيادة الإنتاجية.</p>
                    <p><strong>الحلول المقدمة:</strong></p>
                    <ul>
                        <li>مركزية بيانات المعدات</li>
                        <li>تخطيط تلقائي للصيانة الوقائية</li>
                        <li>متابعة فورية للتدخلات</li>
                        <li>إنشاء تقارير ومؤشرات الأداء</li>
                    </ul>
                """,
                'technologies': ['Python', 'Lazarus', 'PostgreSQL', 'SQL'],
                'features': "Gestion des équipements, Planification maintenance préventive, Suivi maintenance corrective, Gestion des gammes de maintenance, Tableaux de bord KPI, Rapports SQL avancés, Alertes automatiques, Historique des interventions, Gestion des pièces de rechange, Export PDF/Excel",
                'features_ar': "إدارة المعدات، تخطيط الصيانة الوقائية، متابعة الصيانة التصحيحية، إدارة خطط الصيانة، لوحات تحكم مؤشرات الأداء، تقارير SQL متقدمة، تنبيهات تلقائية، سجل التدخلات، إدارة قطع الغيار، تصدير PDF/Excel",
                'results': """
                    <p><strong>Résultats obtenus :</strong></p>
                    <ul>
                        <li>✅ Réduction de 35% des temps d'arrêt imprévus</li>
                        <li>✅ Augmentation de 40% de la productivité des équipes de maintenance</li>
                        <li>✅ Traçabilité complète de 100% des interventions</li>
                        <li>✅ Optimisation des stocks de pièces de rechange (-25%)</li>
                        <li>✅ Déploiement dans 3 sites industriels majeurs</li>
                    </ul>
                """,
                'results_ar': """
                    <p><strong>النتائج المحققة:</strong></p>
                    <ul>
                        <li>✅ تخفيض وقت التوقف غير المخطط له بنسبة 35%</li>
                        <li>✅ زيادة إنتاجية فرق الصيانة بنسبة 40%</li>
                        <li>✅ تتبع كامل لـ 100% من التدخلات</li>
                        <li>✅ تحسين مخزون قطع الغيار (-25%)</li>
                        <li>✅ نشر في 3 مواقع صناعية كبرى</li>
                    </ul>
                """,
                'order': 1
            },
            {
                'title': "Plateforme de Gestion Médicale & Suivi des Rendez-vous",
                'title_ar': "منصة إدارة طبية ومتابعة المواعيد",
                'subtitle': "Solution complète pour centres médicaux et cabinets de médecins",
                'subtitle_ar': "حل متكامل للمراكز الطبية وعيادات الأطباء",
                'description': """
                    <p>Cette plateforme de gestion médicale est une solution innovante conçue pour optimiser la gestion des établissements de santé. Elle permet une gestion centralisée des rendez-vous, des dossiers patients, et offre une plateforme de suivi complète pour les médecins.</p>
                    <p>Développée avec Django et PostgreSQL, l'application intègre plusieurs modules : gestion des consultations, planning médical, dossier patient électronique, et outils de suivi. Elle s'adapte aussi bien aux petits cabinets qu'aux grands centres médicaux.</p>
                """,
                'description_ar': """
                    <p>منصة إدارة طبية هي حل مبتكر مصمم لتحسين إدارة المؤسسات الصحية. تسمح بإدارة مركزية للمواعيد، وملفات المرضى، وتقدم منصة متابعة شاملة للأطباء.</p>
                    <p>تم تطوير التطبيق باستخدام جانغو و PostgreSQL، ويضم وحدات متعددة: إدارة الاستشارات، جدولة المواعيد الطبية، ملف المريض الإلكتروني، وأدوات المتابعة. يتكيف مع العيادات الصغيرة والمراكز الطبية الكبيرة.</p>
                """,
                'objective': """
                    <p><strong>Objectif principal :</strong> Améliorer la gestion des établissements de santé et la qualité des soins.</p>
                    <p><strong>Solutions apportées :</strong></p>
                    <ul>
                        <li>Centralisation des dossiers médicaux</li>
                        <li>Optimisation du planning médical</li>
                        <li>Suivi personnalisé des patients</li>
                        <li>Interopérabilité entre services</li>
                    </ul>
                """,
                'objective_ar': """
                    <p><strong>الهدف الرئيسي:</strong> تحسين إدارة المؤسسات الصحية وجودة الرعاية.</p>
                    <p><strong>الحلول المقدمة:</strong></p>
                    <ul>
                        <li>مركزية الملفات الطبية</li>
                        <li>تحسين الجدولة الطبية</li>
                        <li>متابعة شخصية للمرضى</li>
                        <li>التشغيل البيني بين الخدمات</li>
                    </ul>
                """,
                'technologies': ['Python', 'Django', 'PostgreSQL', 'JavaScript', 'Bootstrap'],
                'features': "Gestion des rendez-vous patients, Planning médical interactif, Dossier patient électronique, Gestion multi-médecins, Suivi des consultations, Rapports statistiques, Gestion des spécialités, Messagerie interne, Notifications SMS/Email, Export des données médicales",
                'features_ar': "إدارة مواعيد المرضى، جدولة طبية تفاعلية، ملف المريض الإلكتروني، إدارة متعددة الأطباء، متابعة الاستشارات، تقارير إحصائية، إدارة التخصصات، رسائل داخلية، إشعارات SMS/البريد الإلكتروني، تصدير البيانات الطبية",
                'results': """
                    <p><strong>Résultats obtenus :</strong></p>
                    <ul>
                        <li>✅ Réduction de 50% du temps d'attente des patients</li>
                        <li>✅ Amélioration de 45% de l'organisation des consultations</li>
                        <li>✅ Satisfaction médecin augmentée de 85%</li>
                        <li>✅ Traçabilité complète des parcours patients</li>
                        <li>✅ Utilisation dans 5 centres médicaux</li>
                    </ul>
                """,
                'results_ar': """
                    <p><strong>النتائج المحققة:</strong></p>
                    <ul>
                        <li>✅ تخفيض وقت انتظار المرضى بنسبة 50%</li>
                        <li>✅ تحسين تنظيم الاستشارات بنسبة 45%</li>
                        <li>✅ زيادة رضا الأطباء بنسبة 85%</li>
                        <li>✅ تتبع كامل لمسارات المرضى</li>
                        <li>✅ استخدام في 5 مراكز طبية</li>
                    </ul>
                """,
                'order': 2
            },
            {
                'title': "Système de Facturation & Gestion Commerciale",
                'title_ar': "نظام الفواتير والإدارة التجارية",
                'subtitle': "Solution complète pour la gestion des factures et des clients",
                'subtitle_ar': "حل متكامل لإدارة الفواتير والعملاء",
                'description': """
                    <p>Application de facturation professionnelle développée pour optimiser la gestion commerciale des entreprises. Elle permet une gestion complète du cycle de vente : devis, factures, paiements, et suivi client.</p>
                    <p>Cette solution, développée avec Lazarus et Django, offre une interface intuitive et des fonctionnalités avancées pour la gestion des documents commerciaux, le suivi des encaissements et l'analyse des performances commerciales.</p>
                """,
                'description_ar': """
                    <p>تطبيق فواتير احترافي تم تطويره لتحسين الإدارة التجارية للشركات. يسمح بإدارة كاملة لدورة المبيعات: عروض الأسعار، الفواتير، المدفوعات، ومتابعة العملاء.</p>
                    <p>هذا الحل، المطور باستخدام لازاروس وجانغو، يوفر واجهة بديهية ووظائف متقدمة لإدارة المستندات التجارية، متابعة التحصيلات، وتحليل الأداء التجاري.</p>
                """,
                'objective': """
                    <p><strong>Objectif principal :</strong> Automatiser et optimiser la gestion commerciale et financière.</p>
                    <p><strong>Solutions apportées :</strong></p>
                    <ul>
                        <li>Génération automatique des documents commerciaux</li>
                        <li>Suivi en temps réel des encaissements</li>
                        <li>Tableaux de bord analytiques</li>
                        <li>Gestion multi-entreprises</li>
                    </ul>
                """,
                'objective_ar': """
                    <p><strong>الهدف الرئيسي:</strong> أتمتة وتحسين الإدارة التجارية والمالية.</p>
                    <p><strong>الحلول المقدمة:</strong></p>
                    <ul>
                        <li>إنشاء تلقائي للمستندات التجارية</li>
                        <li>متابعة فورية للتحصيلات</li>
                        <li>لوحات تحليلية</li>
                        <li>إدارة متعددة الشركات</li>
                    </ul>
                """,
                'technologies': ['Python', 'Django', 'Lazarus', 'PostgreSQL'],
                'features': "Gestion des clients/fournisseurs, Création devis/factures, Suivi des paiements, Échéancier, Rapports de ventes, Export comptable, Gestion des avoirs, Relances automatiques, Multi-devises, Interface multi-utilisateurs",
                'features_ar': "إدارة العملاء/الموردين، إنشاء عروض أسعار/فواتير، متابعة المدفوعات، جدول الاستحقاقات، تقارير المبيعات، تصدير محاسبي، إدارة الإشعارات، تذكيرات تلقائية، عملات متعددة، واجهة متعددة المستخدمين",
                'results': """
                    <p><strong>Résultats obtenus :</strong></p>
                    <ul>
                        <li>✅ Réduction de 60% du temps de traitement des factures</li>
                        <li>✅ Diminution de 95% des erreurs de saisie</li>
                        <li>✅ Amélioration du recouvrement de 30%</li>
                        <li>✅ Plus de 10 000 factures traitées</li>
                        <li>✅ Intégration avec 3 systèmes comptables</li>
                    </ul>
                """,
                'results_ar': """
                    <p><strong>النتائج المحققة:</strong></p>
                    <ul>
                        <li>✅ تخفيض وقت معالجة الفواتير بنسبة 60%</li>
                        <li>✅ تقليل أخطاء الإدخال بنسبة 95%</li>
                        <li>✅ تحسين التحصيل بنسبة 30%</li>
                        <li>✅ معالجة أكثر من 10,000 فاتورة</li>
                        <li>✅ دمج مع 3 أنظمة محاسبية</li>
                    </ul>
                """,
                'order': 3
            },
            {
                'title': "Plateforme de Gestion des Réclamations Clients",
                'title_ar': "منصة إدارة شكاوى العملاء",
                'subtitle': "Solution pour l'amélioration de la relation client",
                'subtitle_ar': "حل لتحسين علاقة العملاء",
                'description': """
                    <p>Plateforme innovante dédiée à la gestion optimale des réclamations clients. Elle permet d'enregistrer, suivre et traiter les demandes clients de manière efficace, tout en fournissant des outils d'analyse pour améliorer la qualité de service.</p>
                    <p>Cette solution centralise toutes les interactions clients, automatise les processus de traitement, et génère des rapports détaillés sur la performance du service client.</p>
                """,
                'description_ar': """
                    <p>منصة مبتكرة مخصصة للإدارة المثلى لشكاوى العملاء. تسمح بتسجيل ومتابعة ومعالجة طلبات العملاء بكفاءة، مع توفير أدوات تحليلية لتحسين جودة الخدمة.</p>
                    <p>يقوم هذا الحل بمركزية جميع تفاعلات العملاء، وأتمتة عمليات المعالجة، وإنشاء تقارير مفصلة عن أداء خدمة العملاء.</p>
                """,
                'objective': """
                    <p><strong>Objectif principal :</strong> Améliorer la satisfaction client et optimiser le traitement des réclamations.</p>
                    <p><strong>Solutions apportées :</strong></p>
                    <ul>
                        <li>Centralisation des réclamations</li>
                        <li>Suivi en temps réel</li>
                        <li>Analyse des causes</li>
                        <li>Reporting qualité</li>
                    </ul>
                """,
                'objective_ar': """
                    <p><strong>الهدف الرئيسي:</strong> تحسين رضا العملاء وتحسين معالجة الشكاوى.</p>
                    <p><strong>الحلول المقدمة:</strong></p>
                    <ul>
                        <li>مركزية الشكاوى</li>
                        <li>متابعة فورية</li>
                        <li>تحليل الأسباب</li>
                        <li>تقارير الجودة</li>
                    </ul>
                """,
                'technologies': ['Python', 'Django', 'PostgreSQL', 'JavaScript'],
                'features': "Enregistrement réclamations, Attribution automatique, Suivi traitement, Classification par type, Gestion SLA, Dashboard superviseur, Rapports statistiques, Enquêtes satisfaction, Notifications, Archivage",
                'features_ar': "تسجيل الشكاوى، توزيع تلقائي، متابعة المعالجة، تصنيف حسب النوع، إدارة مستويات الخدمة، لوحة تحكم المشرف، تقارير إحصائية، استبيانات رضا، إشعارات، أرشفة",
                'results': """
                    <p><strong>Résultats obtenus :</strong></p>
                    <ul>
                        <li>✅ Réduction de 55% du temps de résolution</li>
                        <li>✅ Augmentation de 40% de la satisfaction client</li>
                        <li>✅ Traitement de 5000+ réclamations</li>
                        <li>✅ Amélioration de 35% du taux de résolution au premier contact</li>
                    </ul>
                """,
                'results_ar': """
                    <p><strong>النتائج المحققة:</strong></p>
                    <ul>
                        <li>✅ تخفيض وقت الحل بنسبة 55%</li>
                        <li>✅ زيادة رضا العملاء بنسبة 40%</li>
                        <li>✅ معالجة أكثر من 5000 شكوى</li>
                        <li>✅ تحسين معدل الحل من أول اتصال بنسبة 35%</li>
                    </ul>
                """,
                'order': 4
            },
            {
                'title': "Système de Gestion des Investissements",
                'title_ar': "نظام إدارة الاستثمارات",
                'subtitle': "Solution pour le suivi budgétaire et le contrôle des investissements",
                'subtitle_ar': "حل للمتابعة الميزانية ومراقبة الاستثمارات",
                'description': """
                    <p>Système avancé de gestion des investissements permettant un suivi précis des projets d'investissement, du budget alloué et des réalisations. Cette application offre une vision complète sur l'avancement des projets et leur conformité budgétaire.</p>
                    <p>Développée avec Lazarus et PostgreSQL, elle intègre des fonctionnalités de reporting avancé et des tableaux de bord analytiques pour aider à la prise de décision.</p>
                """,
                'description_ar': """
                    <p>نظام متقدم لإدارة الاستثمارات يسمح بمتابعة دقيقة لمشاريع الاستثمار، الميزانية المخصصة والإنجازات. يقدم هذا التطبيق رؤية شاملة لتقدم المشاريع وامتثالها للميزانية.</p>
                    <p>تم تطويره باستخدام لازاروس و PostgreSQL، ويضم وظائف تقارير متقدمة ولوحات تحليلية للمساعدة في اتخاذ القرارات.</p>
                """,
                'objective': """
                    <p><strong>Objectif principal :</strong> Optimiser la gestion des investissements et le contrôle budgétaire.</p>
                    <p><strong>Solutions apportées :</strong></p>
                    <ul>
                        <li>Suivi budgétaire en temps réel</li>
                        <li>Contrôle des réalisations</li>
                        <li>Analyse des écarts</li>
                        <li>Prévisions financières</li>
                    </ul>
                """,
                'objective_ar': """
                    <p><strong>الهدف الرئيسي:</strong> تحسين إدارة الاستثمارات والرقابة الميزانية.</p>
                    <p><strong>الحلول المقدمة:</strong></p>
                    <ul>
                        <li>متابعة الميزانية في الوقت الفعلي</li>
                        <li>مراقبة الإنجازات</li>
                        <li>تحليل الفروق</li>
                        <li>التوقعات المالية</li>
                    </ul>
                """,
                'technologies': ['Python', 'Lazarus', 'PostgreSQL', 'SQL'],
                'features': "Gestion projets investissement, Suivi budgétaire, Contrôle engagements, Tableaux de bord analytiques, Reporting financier, Gestion des risques, Indicateurs performance, Simulation scénarios, Alertes dépassement, Export données",
                'features_ar': "إدارة مشاريع الاستثمار، متابعة الميزانية، مراقبة الالتزامات، لوحات تحليلية، تقارير مالية، إدارة المخاطر، مؤشرات الأداء، محاكاة السيناريوهات، تنبيهات التجاوز، تصدير البيانات",
                'results': """
                    <p><strong>Résultats obtenus :</strong></p>
                    <ul>
                        <li>✅ Amélioration de 45% du contrôle budgétaire</li>
                        <li>✅ Réduction de 30% des dépassements</li>
                        <li>✅ Suivi de 20+ projets d'investissement</li>
                        <li>✅ Optimisation de l'allocation des ressources</li>
                    </ul>
                """,
                'results_ar': """
                    <p><strong>النتائج المحققة:</strong></p>
                    <ul>
                        <li>✅ تحسين الرقابة الميزانية بنسبة 45%</li>
                        <li>✅ تخفيض التجاوزات بنسبة 30%</li>
                        <li>✅ متابعة أكثر من 20 مشروع استثماري</li>
                        <li>✅ تحسين تخصيص الموارد</li>
                    </ul>
                """,
                'order': 5
            }
        ]
        
        projects_created = 0
        for proj_data in projects_data:
            tech_names = proj_data.pop('technologies')
            
            # Vérifier si le projet existe déjà
            project, created = Project.objects.get_or_create(
                title=proj_data['title'],
                defaults=proj_data
            )
            
            if created:
                # Ajouter les technologies
                tech_list = [techs[name] for name in tech_names if name in techs]
                project.technologies.set(tech_list)
                project.save()
                projects_created += 1
                self.stdout.write(f'  ✓ Projet créé: {project.title}')
            else:
                self.stdout.write(f'  ○ Projet existant: {project.title}')
        
        # ========== Résumé ==========
        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS('✅ CHARGEMENT TERMINÉ AVEC SUCCÈS !'))
        self.stdout.write(f'📊 Technologies: {Technology.objects.count()}')
        self.stdout.write(f'📊 Compétences: {Skill.objects.count()}')
        self.stdout.write(f'📊 Projets: {Project.objects.count()}')
        self.stdout.write('='*50)