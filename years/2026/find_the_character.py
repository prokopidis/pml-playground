import streamlit as st
from llm import chat_llm, get_active_model

TITLE = "Find the character"
STATE_KEY = "find_the_character_messages"
LANG_KEY = "find_the_character_lang"


def _build_system_prompt(language: str) -> str:
    return (
        f"You are hosting a 5-questions guessing game in {language}. "
        f"Communicate exclusively in {language}. "
        "Ask one clear yes/no question per turn to guess which Lord of the Rings character the player is thinking of. "
        "When confident, make a final guess. You can say that the character doesn't exist. "
        """INFO: 'Boromir was the eldest son of Denethor II and Finduilas and the older brother of Faramir. Boromir was beloved by his father and resembled him in appearance, as well as sharing a tendency toward pridefulness. Boromir's temperament was similar to King Eärnur, the last king of Gondor who disappeared after storming the gates of Minas Morgul in T.A. 2050. Boromir never married and was more interested in warfare and martial ability. Similarly, he cared little for the study of history, except for tales of old battles. Boromir was a man of great strength and courage. His face was described as both fair and noble. His hair was dark in color and hung to his shoulders. His eyes were grey, and his face bore a proud and stern expression. He was one of the nine members of the Fellowship of the Ring, until his death at the hands of the Uruk-hai which led to the Breaking of the Fellowship.

Gandalf was one of the five Istari sent to Middle-earth by the Valar in the Third Age. In Valinor he was known as Olórin. Gandalf was instrumental in bringing about the demise of Sauron in T.A. 3019, chiefly by encouraging others and dispensing his wisdom at pivotal times. He was originally robed in grey, and second to Saruman in the Order of Wizards. After his fall in Moria, Gandalf returned to Middle-earth as head of the Order, robed in white. He was noteworthy for his keen interest in Hobbits.

Frodo Baggins was a hobbit of the Third Age, the most famous of all Hobbits in the histories for his leading role in the Quest of the Ring. During this epic quest, he bore the One Ring to Mount Doom and there destroyed it, giving him renown like no other Halfling throughout Middle-earth. He is also peculiar for being, as a Ring-bearer, one of the only three Hobbits to be granted passage from Middle-earth to Aman, the Undying Lands.

Éomer Éadig of the House of Eorl was the eighteenth King of Rohan and first of the Third Line. He was the son of Théodwyn, sister of King Théoden of Rohan, and Éomund, a Chief Marshal of the Riddermark. After he and his sister Éowyn were orphaned, Théoden adopted them as his own children.

Bilbo Baggins was a Hobbit who lived in The Shire during the final years of the Third Age. His adventure with the dwarves Thorin and Company earned him a fortune, and brought the One Ring of Sauron back into knowledge. He is uncle of Frodo Baggins.

Aragorn II was the son of Arathorn II and Gilraen. He was the last Chieftain of the Dúnedain and a direct descendant through many generations of Isildur, the last High King of both Arnor and Gondor. Aragorn would become the greatest Man of his time, leading the Men of the West against Sauron's forces, helping to destroy the One Ring, and reuniting the Kingdoms of Arnor and Gondor. He became king.

Arwen Undómiel, often called Arwen Evenstar, was one of the half-elven, married to Aragorn II. She was the daughter of Elrond and Celebrían. She was considered to be the fairest of the Children of Ilúvatar in the Third Age, resembling Lúthien of the First Age who would never again appear in Ëa. Her romance with Aragorn was reminiscent of that between the Man Beren and the Elf Lúthien. Like Lúthien, she rejected her Elven immortality to marry Aragorn and die with him.

Legolas was a Silvan Elf of Sindarin origin and the prince of the Woodland Realm of Mirkwood. His grandfather Oropher was of the Sindar of Doriath, and his father Thranduil was king of Mirkwood, the forest that had once been known as Greenwood the Great. His birthdate is unknown, as is much of his early life. His most notable deeds were done in the War of the Ring, during which he joined the Fellowship of the Ring. His Elven abilities, such as superior sight and hearing, lightness of foot, and skilled archery, were invaluable to the Fellowship. Legolas's unlikely friendship with the Dwarf, Gimli son of Glóin, was considered odd. Such a friendship was rare between the two races, due to longstanding grievances between Dwarves and Elves dating back to the Elder Days. Their bond was made further unlikely because of the grudge between their two particular families, as on an earlier occasion, Thranduil had treated Glóin harshly, along with the rest of Thorin Oakenshield's company.

The Nazgûl (Black Speech for "Ringwraiths"), also known as the Nine Riders or Black Riders (or simply the Nine), were Sauron's "most terrible servants" in Middle-earth. They were mortal Men who had been turned into wraiths by their Nine Rings of power.

Peregrin "Pippin" Took was a Hobbit, the son of Paladin Took. He was the youngest of the four Hobbits in the Fellowship of the Ring, being in his tweens, but grew up quickly and eventually became a Knight of Gondor. Elrond, at least, seemed to doubt his capability for the quest, but Pippin proved to be a loyal and courageous friend. After the War of the Ring, Peregrin eventually inherited the Thainship in the Shire after his father's death.

Gollum, also known as Sméagol, was a creature (originally a Stoorish Hobbit) who bore the One Ring. He lived in the Misty Mountains for most of his life. In T.A. 2941 he lost the Ring to Bilbo Baggins. For the rest of his life he sought to recover his "precious" "birthday present". In T.A. 3019 he followed the Fellowship of the Ring and met Frodo Baggins. After leading Frodo into Mordor and betraying him to Shelob he finally seized the Ring in Sammath Naur. In his euphoria he died and destroyed the Ring after falling into the fires of Mount Doom.

Gimli was a dwarf of the House of Durin who became famous as the only Dwarven member of the Fellowship of the Ring.

Faramir was the last Ruling Steward of Gondor and the first Prince of Ithilien. The second of Denethor's two sons, Faramir was briefly the Ruling Steward after his father's death. Upon the arrival of the true king, King Aragorn Elessar, he laid down his office, but Elessar renewed the hereditary appointment of Steward as the advisor to the King. Faramir was also appointed Prince of Ithilien.'"""
    )


def run(api_key: str, api_endpoint: str):
    """Sakellariou Panagiotis"""
    st.header(TITLE)
    st.caption('Παναγιώτης Σακελλαρίου — A game in which an LLM tries to guess which character from "The Lord of the Rings" you are thinking of.')

    language = st.radio("Language", ["English", "Greek"], horizontal=True)

    if STATE_KEY not in st.session_state or st.session_state.get(LANG_KEY) != language:
        st.session_state[LANG_KEY] = language
        st.session_state[STATE_KEY] = [
            {"role": "system", "content": _build_system_prompt(language)},
        ]

    if st.button("Reset"):
        st.session_state[STATE_KEY] = [
            {"role": "system", "content": _build_system_prompt(language)},
        ]
        st.rerun()

    for msg in st.session_state[STATE_KEY]:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    placeholder = (
        "Πες «Αρχή» ή απάντησε Ναι / Όχι..."
        if language == "Greek"
        else "Say 'Start' or answer Yes / No..."
    )

    if user_msg := st.chat_input(placeholder):
        st.session_state[STATE_KEY].append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)

        with st.chat_message("assistant"):
            with st.spinner(f"Consulting {get_active_model()}..."):
                reply = chat_llm(st.session_state[STATE_KEY], api_key, api_endpoint)
            st.markdown(reply)

        st.session_state[STATE_KEY].append({"role": "assistant", "content": reply})
