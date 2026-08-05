"""
Données de démonstration : peuplent l'application au tout premier lancement
(uniquement si la base est vide), pour que l'app soit utilisable et
démonstrative immédiatement, tout en restant 100% éditable/supprimable
par l'utilisateur ensuite.
"""

DEMO_DECKS = [
    {
        "name": "Vocabulaire Anglais",
        "description": "Mots et expressions de base",
        "icon": "🗣",
        "color": "#3B82F6",
        "cards": [
            ("Hello", "Bonjour"),
            ("Thank you", "Merci"),
            ("Please", "S'il vous plaît"),
            ("Goodbye", "Au revoir"),
            ("How are you?", "Comment vas-tu ?"),
            ("I don't understand", "Je ne comprends pas"),
            ("What time is it?", "Quelle heure est-il ?"),
            ("See you tomorrow", "À demain"),
        ],
    },
    {
        "name": "Espagnol Essentiel",
        "description": "Premiers mots en espagnol",
        "icon": "🌍",
        "color": "#EF4444",
        "cards": [
            ("Hola", "Bonjour"),
            ("Gracias", "Merci"),
            ("Por favor", "S'il te plaît"),
            ("Buenos días", "Bon matin"),
            ("¿Cómo estás?", "Comment vas-tu ?"),
            ("Adiós", "Au revoir"),
            ("Sí / No", "Oui / Non"),
        ],
    },
    {
        "name": "Tables de Multiplication",
        "description": "Tables de 6 à 9",
        "icon": "➗",
        "color": "#F59E0B",
        "cards": [
            ("6 × 7", "42"),
            ("7 × 8", "56"),
            ("8 × 9", "72"),
            ("9 × 9", "81"),
            ("6 × 6", "36"),
            ("7 × 7", "49"),
            ("8 × 8", "64"),
            ("9 × 6", "54"),
        ],
    },
    {
        "name": "Capitales du Monde",
        "description": "Pays et leurs capitales",
        "icon": "🌍",
        "color": "#10B981",
        "cards": [
            ("Capitale du Bénin", "Porto-Novo"),
            ("Capitale du Nigeria", "Abuja"),
            ("Capitale du Sénégal", "Dakar"),
            ("Capitale de la France", "Paris"),
            ("Capitale du Ghana", "Accra"),
            ("Capitale du Togo", "Lomé"),
            ("Capitale du Japon", "Tokyo"),
            ("Capitale du Canada", "Ottawa"),
        ],
    },
    {
        "name": "Histoire du Bénin",
        "description": "Repères historiques clés",
        "icon": "🏛",
        "color": "#8B5CF6",
        "cards": [
            ("Ancien nom du Bénin avant 1975", "Dahomey"),
            ("Année de l'indépendance du Bénin", "1960"),
            ("Royaume historique célèbre du Bénin", "Royaume d'Abomey (Danxomè)"),
            ("Site historique classé à l'UNESCO au Bénin", "Palais royaux d'Abomey"),
            ("Date du changement de nom en Bénin", "1975"),
        ],
    },
    {
        "name": "Grammaire Française",
        "description": "Conjugaison et règles de base",
        "icon": "📖",
        "color": "#EC4899",
        "cards": [
            ("Conjugue 'être' au présent, 1ère pers. sing.", "Je suis"),
            ("Conjugue 'avoir' au présent, 3e pers. plur.", "Ils ont"),
            ("Pluriel de 'cheval'", "Chevaux"),
            ("Participe passé de 'faire'", "Fait"),
            ("Féminin de 'acteur'", "Actrice"),
            ("Contraire de 'toujours'", "Jamais"),
        ],
    },
    {
        "name": "Biologie - Corps Humain",
        "description": "Notions essentielles",
        "icon": "🧠",
        "color": "#14B8A6",
        "cards": [
            ("Organe qui pompe le sang", "Le cœur"),
            ("Nombre d'os chez un adulte", "206"),
            ("Organe de la respiration", "Les poumons"),
            ("Plus grand organe du corps", "La peau"),
            ("Organe qui filtre le sang", "Les reins"),
            ("Cellule qui transporte l'oxygène", "Le globule rouge"),
        ],
    },
    {
        "name": "Chimie - Tableau Périodique",
        "description": "Symboles et éléments",
        "icon": "⚗",
        "color": "#06B6D4",
        "cards": [
            ("Symbole de l'Oxygène", "O"),
            ("Symbole de l'Or", "Au"),
            ("Symbole du Fer", "Fe"),
            ("Symbole de l'Hydrogène", "H"),
            ("Symbole du Sodium", "Na"),
            ("Formule chimique de l'eau", "H₂O"),
        ],
    },
    {
        "name": "Programmation Python - Bases",
        "description": "Vocabulaire et syntaxe",
        "icon": "💻",
        "color": "#3B82F6",
        "cards": [
            ("Mot-clé pour définir une fonction", "def"),
            ("Type de donnée pour du texte", "str"),
            ("Comment créer une boucle sur 5 valeurs", "for i in range(5):"),
            ("Mot-clé pour une condition", "if"),
            ("Symbole de commentaire en Python", "#"),
            ("Fonction pour afficher du texte", "print()"),
        ],
    },
    {
        "name": "Culture Générale",
        "description": "Un peu de tout",
        "icon": "🎬",
        "color": "#F97316",
        "cards": [
            ("Nombre de continents", "7 (parfois compté 6)"),
            ("Plus long fleuve d'Afrique", "Le Nil"),
            ("Langue la plus parlée au monde", "Le mandarin"),
            ("Planète la plus proche du Soleil", "Mercure"),
            ("Inventeur de l'ampoule électrique", "Thomas Edison (perfectionnement)"),
        ],
    },
    {
        "name": "Droit - Notions Clés",
        "description": "Vocabulaire juridique de base",
        "icon": "⚖",
        "color": "#8B5CF6",
        "cards": [
            ("Ensemble des règles qui organisent la vie en société", "Le droit"),
            ("Accord entre deux parties créant des obligations", "Un contrat"),
            ("Personne qui rend la justice", "Le juge"),
            ("Texte fondamental d'un État", "La Constitution"),
            ("Principe : on est innocent tant que non prouvé coupable", "Présomption d'innocence"),
        ],
    },
    {
        "name": "Économie - Notions de Base",
        "description": "Vocabulaire économique essentiel",
        "icon": "💰",
        "color": "#10B981",
        "cards": [
            ("Hausse générale et durable des prix", "L'inflation"),
            ("Monnaie utilisée par le Bénin", "Le franc CFA"),
            ("Différence entre ce qu'on gagne et dépense", "L'épargne / le solde"),
            ("Organisme qui régule la monnaie", "La banque centrale"),
            ("Loi de l'offre et de la...", "Demande"),
        ],
    },
    {
        "name": "Géographie du Bénin",
        "description": "Villes, régions, repères",
        "icon": "🌱",
        "color": "#EF4444",
        "cards": [
            ("Plus grande ville économique du Bénin", "Cotonou"),
            ("Fleuve principal du Bénin", "L'Ouémé"),
            ("Pays voisin à l'ouest du Bénin", "Le Togo"),
            ("Pays voisin à l'est du Bénin", "Le Nigeria"),
            ("Nombre approximatif de départements du Bénin", "12"),
        ],
    },
    {
        "name": "Informatique - Vocabulaire",
        "description": "Termes techniques courants",
        "icon": "💻",
        "color": "#6366F1",
        "cards": [
            ("Mémoire vive de l'ordinateur", "RAM"),
            ("Logiciel qui gère le matériel", "Le système d'exploitation"),
            ("Réseau mondial de réseaux", "Internet"),
            ("Ensemble d'instructions pour l'ordinateur", "Un programme / algorithme"),
            ("Protection contre les accès non autorisés", "La sécurité informatique"),
        ],
    },
    {
        "name": "Littérature - Auteurs",
        "description": "Grands noms de la littérature",
        "icon": "📚",
        "color": "#EC4899",
        "cards": [
            ("Auteur béninois de 'Doguicimi'", "Paul Hazoumè"),
            ("Auteur de 'Les Misérables'", "Victor Hugo"),
            ("Auteur sénégalais de 'Une si longue lettre'", "Mariama Bâ"),
            ("Auteur de 'L'Étranger'", "Albert Camus"),
            ("Poète et président sénégalais", "Léopold Sédar Senghor"),
        ],
    },
    {
        "name": "Anglais - Verbes Irréguliers",
        "description": "Formes de base à connaître",
        "icon": "🗣",
        "color": "#F59E0B",
        "cards": [
            ("go (passé simple)", "went"),
            ("be (passé simple)", "was / were"),
            ("have (passé simple)", "had"),
            ("do (passé simple)", "did"),
            ("see (passé simple)", "saw"),
            ("take (passé simple)", "took"),
        ],
    },
]


def populate(db):
    """Insère tout le contenu de démonstration (utilisé au tout premier
    lancement, quand la base est complètement vide)."""
    for deck_info in DEMO_DECKS:
        _insert_one(db, deck_info)


def populate_missing(db) -> int:
    """Ajoute uniquement les paquets de démo qui n'existent pas déjà
    (comparaison par nom), sans jamais créer de doublon ni toucher aux
    paquets existants de l'utilisateur. Utilisable à tout moment, par
    exemple depuis les Réglages. Renvoie le nombre de paquets ajoutés."""
    existing_names = {d.name.strip().lower() for d in db.get_all_decks()}
    added = 0
    for deck_info in DEMO_DECKS:
        if deck_info["name"].strip().lower() in existing_names:
            continue
        _insert_one(db, deck_info)
        added += 1
    return added


def _insert_one(db, deck_info):
    deck_id = db.insert_deck(
        deck_info["name"],
        deck_info["description"],
        deck_info["icon"],
        deck_info["color"],
    )
    for question, answer in deck_info["cards"]:
        db.insert_flashcard(deck_id, question, answer)
