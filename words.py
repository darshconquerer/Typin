import random

WORDS = {
    "easy": list(dict.fromkeys(
        "able act add age ago air all also am an and any "
        "back bad bag ball band bank base bath be bear beat bed "
        "came can car card case cat catch cell cent chair cheap check "
        "dark data date day dead deal dear deep desk did die dog "
        "each ear early east easy eat edge egg end even eye exit "
        "fall far farm fast fear feed few field fight fill film find "
        "game gave get girl give glad glass go gold good got grass "
        "hair half hand hang hard has hat he head hear heart heat "
        "ice idea if ill in ink into iron is it item its "
        "jab jack jade jail jam jar jaw jazz jeep jet job join "
        "keen keep kept key kick kid kill kind king kiss kit knee "
        "lake lamp land last late laugh law lay lead learn leave left "
        "made main make man many map mark may me mean meet men "
        "nail name near neat neck nest next nice night nine none north "
        "oak oar odd off oil old on once one only or out "
        "pack page pain pair pale park part pass past path pay pen "
        "quad quit quiz quote "
        "race rain raise ran rate reach read real red rest rice ride "
        "sad safe said sail salt same sand save saw say sea see "
        "table tail take talk tall tape task tea tell ten than that "
        "ugly undo unit unto up upon urge urn us use used user "
        "van vase vast vat veal veer veil vein vent verb very vest "
        "wait walk wall want warm wash "
        "xray xmas "
        "yak yam yard yarn yawn year yell yes yet yoga you your "
        "zany zap zeal zero zest zeta zinc zing zip zone zoo zoom".split()
    )),
    "medium": list(dict.fromkeys(
        "absorb accept access account achieve acquire action active actual adapt address adjust "
        "balance barrier battery battle beauty belief belong beneath benefit beside beyond border "
        "camera cancel canvas carbon career carpet castle casual center central century certain "
        "damage danger dealer debate decade decent decide declare decline defeat defend define "
        "edition effort elder elect element elevate emerge empire employ enable endorse energy "
        "fabric factor fairly family famous father feature fellow female figure filter finance "
        "gallery garden gather gender gentle global golden govern gradual grain granted gravity "
        "handle happen harbor health helmet hidden history hollow honest horizon hostile humble "
        "ignore image impact import impose income indeed index infant inform injury intend "
        "jacket jagged jargon jealous jersey jigsaw joinery journal journey joyful judges junior "
        "karate keeper kernel kettle keypad kidney kindly kingdom kinship kitchen knight knock "
        "ladder launch lawyer layout leader league legacy legend lesson letter likely listen "
        "machine manage manner margin market master matter medium member memory mental method "
        "narrow nation native nature nearby nearly needle neither nephew nervous network normal "
        "object obtain occupy offend office online option orange origin outcome outline output "
        "packet palace parent partly patrol people period permit person phrase planet policy "
        "quaint quarrel quarter quiet "
        "random rather reason recall recent record reduce reform regard region remain remote "
        "safety sample scheme school screen search season second secret select settle simple "
        "tackle talent target temple theory thread timber tissue toggle travel tunnel typical "
        "unable uneven unfair unfold unique unite unless unlike update upload urgent useful "
        "vacant vacuum valley vanish vector velvet vendor verify vessel victim visual volume "
        "wander wealth weapon window winter wonder "
        "xenon xylem "
        "yachting yardage yardstick yawning yearling yearning yellowish yesterday yielding youngster yourself youthful "
        "zealot zealous zenith zephyr zestful zigzagging zillion zippered zodiac zombie zoning zucchini".split()
    )),
    "hard": list(dict.fromkeys(
        "abbreviate aberration abolitionist abstractly abundance academician accelerate acceptable accessible accidental accommodate accomplishment "
        "backtracking bandwidth bankruptcy barbarian beneficial benevolence bibliography bilingual biographical blacksmith blueprint breakthrough "
        "calculation calibration camouflage capability capitalism catastrophe championship characteristic civilization clarification collaboration communication "
        "decentralized declaration deficiency definition degeneration deliberation democracy demographic demonstration department deployment determination "
        "eccentricity ecological economics efficiency elaboration electricity elimination embarrassment empirical encyclopedia engineering environmental "
        "fabrication facilitate familiarity fascinating feasibility federation fluorescence foreshadowing fortification fragmentation fundamental furthermore "
        "generalization generation generosity geographical geological geometry globalization governance grandmother gratitude gravitational guarantee "
        "hallucination handicapped headquarters hemisphere hereditary heterogeneity hierarchical highlighting hindrance historically hospitality humanitarian "
        "identification ideological illumination illustration imagination implementation implication improvement independence infrastructure inheritance intellectual "
        "jaundiced jeopardize jocularity journalistic joviality jubilantly judgmental judiciously jurisdiction jurisprudence justification juxtaposition "
        "kaleidoscope keepsakes keyboarding kidnapped kilobyte kilometer kindheartedness kinematics kindergarten kleptomania knighthood knowledgeable "
        "laboratory labyrinth lamentation landscaping leadership legislation legitimacy lexicography liberalization likelihood linguistics longitudinal "
        "magnificent maintenance manipulation manufacture masterpiece mathematics meaningful mechanism methodology metropolitan microbiological mobilization "
        "nanotechnology nationality navigation negotiation neighborhood nevertheless nonexistence normalization noteworthy notification nourishment nullification "
        "obfuscation obligation observation obstruction occasionally occupational occurrence optimization orchestration organization orientation overwhelming "
        "parliamentary participation partnership perception performance personality perspective phenomenon philosophical photography predisposition psychological "
        "quadrilateral qualification quantitative questionnaire "
        "radioactive rationalization realization recognition recommendation reconciliation reconstruction refrigeration rehabilitation reinforcement representation revolutionary "
        "satisfaction scholarship scientific secondary sensitization significance simplification sophistication specification standardization subscription sustainability "
        "telecommunication temperament temperature terrestrial theoretical therapeutic thermometer thoroughness transformation transmission transparency troubleshooting "
        "ultraviolet unavailability unbelievable uncertainty unconditional unconventional underestimation unemployment unfortunately unification universality unpredictable "
        "vaccination validation variability vegetation verification versatility veterinarian vibration victimization visualization vocabulary vulnerability "
        "wallpaper warehouse waterproof wilderness withdrawal wonderment "
        "xenophobia xerography "
        "yardmaster yearbooks yellowhammer yellowthroat yesteryear yieldingly yodelers yoghurts yokefellow youngberry youngish youthfulness "
        "zealously zenithal zephyrous zeroing zigzaggedly zincography zirconiums zitherists zoogeography zoological zoophyte zygomorphic".split()
    )),
}     
def generate(difficulty: str, count: int, punctuation = False, numbers = False) -> str:
    """Return `count` random words joined by spaces."""
    pool = WORDS[difficulty.lower()]
    items =  [random.choice(pool) for _ in range(count)]

    if numbers:
        for start in range(0, count, 5):
            index = random.randrange(start, min(start + 5, count))
            items[index] = str(random.randint(1, 999))
    if punctuation and items:
        for index in range(3, count - 1, 4):
            items[index] += random.choice(",.!?")
        items[-1] += random.choice(",.!?")
    return " ".join(items)