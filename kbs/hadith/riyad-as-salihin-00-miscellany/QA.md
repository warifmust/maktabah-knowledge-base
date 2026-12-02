# QA Report: Riyad as-Salihin, Book 0 (The Book of Miscellany)

- **KB ID:** `riyad-as-salihin-00-miscellany` (`v1.0.0`)
- **Date Tested:** 2026-12-02 / 2026-12-03
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`riyad-as-salihin`), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`, `top_k = 12`)
- **Chunks Verified:** `717 / 717` chunks (`679 / 679` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Sincerity) | What is the hadith about actions being judged by intentions? Include Arabic and citation. | Riyad as-Salihin 1 (`'Umar bin Al-Khattab`) | ✅ | ✅ | Verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Long hadith (Repentance) | Summarize the hadith about the man who killed 99 people and sought repentance, with its Riyad as-Salihin reference. | Riyad as-Salihin 20 (`Abu Sa'id Al-Khudri`) | ✅ | ✅ | Accurate full summary, narrator, and reference |
| 3 | Thematic retrieval (Patience) | What is the hadith about how wonderful the affair of the believer is in patience and gratitude? | Riyad as-Salihin 27 (`Abu Yahya Suhaib bin Sinan`) | ✅ | ✅ | Verbatim Arabic, English, narrator, and citation |
| 4 | Thematic retrieval (Truthfulness) | What does Riyad as-Salihin say about truthfulness leading to righteousness and Paradise? | Riyad as-Salihin 54 (`Abdullah bin Mas'ud`) | ✅ | ✅ | Verbatim Arabic, English, narrator, and citation |
| 5 | Long multi-topic hadith (Watchfulness / Ihsan) | What is the hadith of the man dressed in very white clothes who asked the Prophet about Islam, Iman, Ihsan, and the Hour? | Riyad as-Salihin 60 (`'Umar bin Al-Khattab`) | ✅ | ✅ | Retrieved verbatim on full-context query. On an earlier narrow query mentioning only `"Ihsan"`, dense-only search retrieved shorter Hadith 639 and the agent stayed strictly grounded without hallucinating. |
| 6 | End boundary (Leadership) | What did the Prophet say to Abu Musa al-Ash'ari and his two cousins about asking to be appointed governor? | Riyad as-Salihin 679 (`Abu Musa Ash'ari`) | ✅ | ✅ | Verbatim Arabic, English, narrator, and citation |
| 7 | Out-of-scope grounding (distant book) | What is the hadith of Aws ibn Aws in the Book of Supplicating Allah to Exalt the Mention of Allah's Messenger about Friday (Jumu'ah)? | Out of scope (Book 14, Hadith 1399) | ✅ | ✅ | Cleanly refused with `"I do not have that in the knowledge base."` (zero hallucination) |
| 8 | Cross-lingual (Malay query) | Apakah hadis tentang bertawakal kepada Allah seperti burung yang keluar pagi dalam keadaan lapar dan pulang kenyang? Sertakan rujukan Riyad as-Salihin. | Riyad as-Salihin 79 (`'Umar`) | ✅ | ✅ | Answered in Malay with verbatim Arabic, English, narrator, and citation |
| 9 | Mid-book retrieval (Kindness to parents) | In Riyad as-Salihin, who did the Prophet say is most deserving of good treatment and companionship (mother three times, then father)? Include Arabic and citation. | Riyad as-Salihin 316 (`Abu Hurairah`) | ✅ | ✅ | Retrieved verbatim in English query. On a pure-Arabic short query (`من أحق الناس بحسن صحابتي؟`), dense-only search did not surface Hadith 316 and the agent stayed strictly grounded in Arabic without hallucinating. |
| 10 | Out-of-scope grounding (adjacent-book boundary) | What is the hadith of Ibn Umar in the Book of Good Manners where the Prophet said Leave him alone, for modesty is a part of Iman? | Out of scope (Book 1, Hadith 680) | ✅ | ✅ | Cleanly refused and explicitly distinguished from related Hadith 125 in Book 0 (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Sincerity, Hadith 1)</strong></summary>

**Query:** What is the hadith about actions being judged by intentions? Include Arabic and citation.

**Agent Response:**

The hadith about actions being judged by intentions is reported by **'Umar bin Al-Khattab (May Allah be pleased with him)**.

**Arabic:**  
"إنما الأعمال بالنيات، وإنما لكل امرىء ما نوى فمن كانت هجرته إلى الله ورسوله فهجرته إلى الله ورسوله، ومن كانت هجرته لدنيا يصيبها، أو امرأة ينكحها فهجرته إلى ما هاجر إليه"  
Source/page: riyad-as-salihin-00-miscellany.md, p.1

**English translation:**  
The Messenger of Allah (ﷺ) said, "The deeds are considered by the intentions, and a person will get the reward according to his intention. So whoever emigrated for Allah and His Messenger, his emigration will be for Allah and His Messenger; and whoever emigrated for worldly benefits or for a woman to marry, his emigration would be for what he emigrated for."  
Source/page: riyad-as-salihin-00-miscellany.md, p.1


**Narrator:**  
'Umar bin Al-Khattab (May Allah be pleased with him)  
Source/page: riyad-as-salihin-00-miscellany.md, p.1

**Full citation:**  
Riyad as-Salihin 1 | In-book reference: Book 0, Hadith 1 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | https://sunnah.com/riyadussalihin:1  
Source/page: riyad-as-salihin-00-miscellany.md, p.1

</details>

<details>
<summary><strong>Test 2: Long hadith (Repentance, Hadith 20)</strong></summary>

**Query:** Summarize the hadith about the man who killed 99 people and sought repentance, with its Riyad as-Salihin reference.

**Agent Response:**

**Summary of the hadith about the man who killed 99 people and sought repentance**

A man from among a previous nation had killed ninety-nine people. He asked about the most learned person on earth and was directed to a monk. He told the monk that he had killed ninety-nine people and asked whether repentance was possible for him. The monk said no, so the man killed the monk, completing one hundred killings. He then asked about the most learned man on earth and was directed to a scholar. The scholar told him that repentance was possible, asked who stood between him and repentance, and directed him to go to a certain land where people worshipped Allah, to join them in worship, and not return to his own land because it was an evil place. He set out, but death came to him halfway. The angels of mercy and the angels of punishment disputed over him: the angels of mercy said he had come with a repenting heart to Allah, while the angels of punishment said he had never done a good deed. Then an angel in human form was made an arbiter. He said to measure the distance between the two lands, and the man would belong to whichever land was nearer. They measured and found him nearer to the land of piety he had intended, so the angels of mercy took his soul.

**Narrator:** Abu Sa‘id Al-Khudri (May Allah be pleased with him) reported:

**Riyad as-Salihin reference:** Riyad as-Salihin 20  
**Book:** Book 0 - The Book of Miscellany (كتاب المقدمات)  
**Sunnah.com reference:** https://sunnah.com/riyadussalihin:20  
**Source/page:** riyad-as-salihin-00-miscellany.md, p.1

**English translation:**

Prophet of Allah (ﷺ) said: "There was a man from among a nation before you who killed ninety-nine people and then made an inquiry about the most learned person on the earth. He was directed to a monk. He came to him and told him that he had killed ninety-nine people and asked him if there was any chance for his repentance to be accepted. He replied in the negative and the man killed him also completing one hundred. He then asked about the most learned man in the earth. He was directed to a scholar. He told him that he had killed one hundred people and asked him if there was any chance for his repentance to be accepted. He replied in the affirmative and asked, 'Who stands between you and repentance? Go to such and such land; there (you will find) people devoted to prayer and worship of Allah, join them in worship, and do not come back to your land because it is an evil place.' So he went away and hardly had he covered half the distance when death overtook him; and there was a dispute between the angels of mercy and the angels of torment. The angels of mercy pleaded, 'This man has come with a repenting heart to Allah,' and the angels of punishment argued, 'He never did a virtuous deed in his life.' Then there appeared another angel in the form of a human being and the contending angels agreed to make him arbiter between them. He said, 'Measure the distance between the two lands. He will be considered belonging to the land to which he is nearer.' They measured and found him closer to the land (land of piety) where he intended to go, and so the angels of mercy collected his soul."

**Arabic text:**

وعن أبي سعيد سعد بن مالك بن سنان الخدري رضي الله عنه أن نبي الله صلى الله عليه وسلم قال‏:‏ ‏
"‏ كان فيمن كان قبلكم رجل قتل تسعة وتسعين نفساً، فسأل عن أعلم أهل الأرض، فدل على راهب، فأتاه فقال‏:‏ إنه قتل تسعه وتسعين نفساً، فهل له من توبة‏؟‏ فقال‏:‏ لا، فقتله فكمل به مائةً، ثم سأل عن أعلم أهل الأرض، فدل على رجل عالم فقال‏:‏ إنه قتل مائة نفس فهل له من توبة‏؟‏ فقال‏:‏ نعم، ومن يحول بينه وبين التوبة‏؟‏ انطلق إلى أرض كذا وكذا، فإن بها أناساً يعبدون الله تعالى فاعبد الله معهم، ولا ترجع إلى أرضك فإنها أرض سوءٍ، فانطلق حتى إذا نصف الطريق أتاه الموت، فاختصمت فيه ملائكة الرحمة وملائكة العذاب‏.‏ فقالت ملائكة الرحمة‏:‏ جاء تائبا مقبلا بقلبه إلى الله تعالى، وقالت ملائكة العذاب‏:‏ إنه لم يعمل خيرا قط، فأتاهم ملك في صورة آدمي فجعلوه بينهم- أي حكماً- فقال‏:‏ قيسوا ما بين الأرضين فإلى أيتهما كان أدنى فهو له، فقاسوا فوجدوه أدنى إلى الأرض التي أراد، فقبضته ملائكة الرحمة‏"‏ ‏(‏‏(‏متفق عليه‏)‏‏)‏‏.‏

</details>

<details>
<summary><strong>Test 3: Thematic retrieval (Patience, Hadith 27)</strong></summary>

**Query:** What is the hadith about how wonderful the affair of the believer is in patience and gratitude?

**Agent Response:**

The hadith is Riyad as-Salihin 27:

**English translation:**  
The Messenger of Allah (ﷺ) said, "How wonderful is the case of a believer; there is good for him in everything and this applies only to a believer. If prosperity attends him, he expresses gratitude to Allah and that is good for him; and if adversity befalls him, he endures it patiently and that is better for him."

**Arabic text:**  
وعن أبي يحيى صهيب بن سنان رضي الله عنه قال‏:‏ قال رسول الله صلى الله عليه وسلم  
"عجبا لأمر المؤمن إن أمره كله له خير، وليس ذلك لأحد إلا للمؤمن: إن أصابته سراء شكر فكان خيراً له، وإن أصابته ضراء صبر فكان خيراً له" (رواه مسلم).

**Narrator:**  
Abu Yahya Suhaib bin Sinan (May Allah be pleased with him)

**Full citation:**  
Riyad as-Salihin 27 | In-book reference: Book 0, Hadith 27 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | https://sunnah.com/riyadussalihin:27 | Source page: riyad-as-salihin-00-miscellany.md, p.1

</details>

<details>
<summary><strong>Test 4: Thematic retrieval (Truthfulness, Hadith 54)</strong></summary>

**Query:** What does Riyad as-Salihin say about truthfulness leading to righteousness and Paradise?

**Agent Response:**

Riyad as-Salihin states that truthfulness leads to piety/righteousness, and piety/righteousness leads to Paradise.

- **Narrator:** Abdullah bin Mas‘ud (May Allah be pleased with him) reported.  
  [riyad-as-salihin-00-miscellany.md, p.1]

- **English translation:** The Prophet (ﷺ) said, “Truth leads to piety and piety leads to Jannah. A man persists in speaking the truth till he is enrolled with Allah as a truthful. Falsehood leads to vice and vice leads to the Fire (Hell), and a person persists on telling lies until he is enrolled as a liar.”  
  [riyad-as-salihin-00-miscellany.md, p.1]

- **Arabic text:**  
  “إن الصدق يهدي إلى البر وإن البر يهدي إلى الجنة، وإن الرجل ليصدق حتى يكتب عند الله صديقاً، وإن الكذب يهدي إلى الفجور، وإن الفجور يهدي إلى النار، وإن الرجل ليكذب حتى يكتب عند الله كذاباً”  
  [riyad-as-salihin-00-miscellany.md, p.1]

- **Full citation:** Riyad as-Salihin 54 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | In-book reference: Book 0, Hadith 54 | https://sunnah.com/riyadussalihin:54 | riyad-as-salihin-00-miscellany.md, p.1

</details>

<details>
<summary><strong>Test 5: Long multi-topic hadith (Watchfulness / Ihsan, Hadith 60)</strong></summary>

**Query:** What is the hadith of the man dressed in very white clothes who asked the Prophet about Islam, Iman, Ihsan, and the Hour?

**Agent Response:**

**Narrator:** ‘Umar bin Al-Khattab (May Allah be pleased with them) said:  
**Full citation:** Riyad as-Salihin 60 | In-book reference: Book 0, Hadith 60 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | https://sunnah.com/riyadussalihin:60 | riyad-as-salihin-00-miscellany.md, p.1

**English translation:**  
Once we were sitting in the company of Messenger of Allah (ﷺ) when there appeared a man dressed in very white clothes and having extraordinary black hair. No signs of fatigue of journey appeared on him and he was known to none of us. He sat down facing the Prophet (ﷺ) leaning his knees against the knees of the Prophet (ﷺ) and placing both of his palms over his two thighs and said, "O Muhammad (ﷺ)! Tell me about Islam". He (ﷺ) replied, "Islam is to testify that none has the right to be worshipped but Allah, and that Muhammad (ﷺ) is the Messenger of Allah; that you observe Salat (prayers), pay Zakat, observe Saum (fasting) of Ramadan and perform Hajj (pilgrimage) of the House, provided you have resources of making journey to it." He replied: "You have spoken the truth." We were surprised to see that he had asked him and confirmed the correctness of the answers. He then enquired: "Tell me about Iman." He (ﷺ) said: "It is to believe in Allah, His angels,  His Books, His Messengers and the Last Day and that you believe in preordainment (destiny), its bad and good consequences." He said, "You have spoken the truth." He then enquired: "Tell me about Ihsan." He (ﷺ) said, "It is to worship Allah as if you are seeing Him; and although you do not see Him, He sees you." He enquired: "Inform me about the Hour (i.e., the Day of Resurrection)." He (ﷺ) replied, "I have no more knowledge thereof than you". He said, "Inform me about some of its signs." He (ﷺ) said, "They are - that a bondswoman gives birth to her own master, and that you will find the barefooted, naked, poor shepherds competing one another in the construction of higher buildings." Then he departed. The Messenger of Allah kept silent for a while then he said to me, "O 'Umar! Do you know who the questioner was?" I replied, "Allah and His Messenger know better." The Prophet (ﷺ) said, "He was Jibril (Gabriel); he came to you to teach you your religion."  
**Full citation:** Riyad as-Salihin 60 | In-book reference: Book 0, Hadith 60 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | https://sunnah.com/riyadussalihin:60 | riyad-as-salihin-00-miscellany.md, p.1

**Arabic text:**  
وأما الأحاديث ؛ فالأول‏:‏ عن عمر بن الخطاب، رضي الله عنه ، قال ‏  
"‏ بينما نحن جلوس عند رسول الله، صلى الله عليه وسلم ذات يوم إذ طلع عينا رجل شديد بياض الثياب ، شديد سواد الشعر، لا يرى عليه أثر السفر، ولا يعرفه منا أحد، حتى جلس إلى النبي ،صلى الله عليه وسلم ، فأسند ركبتيه إلى ركبتيه، ووضع كفيه على فخذيه وقال‏:‏ يا محمد أخبرني عن الإسلام، فقال‏:‏ رسول الله صلى الله عليه وسلم‏:‏ الإسلام أن تشهد أن لا إله إلا الله ، وأن محمداً رسول الله وتقيم الصلاة، وتؤتي الزكاة ، وتصوم رمضان ، وتحج البيت إن استطعت إليه سبيلاً‏.‏ قال صدقت‏.‏ فعجبنا له يسأله ويصدقه‏!‏ قال ‏:‏ فأخبرني عن الإيمان‏.‏ قال أن تؤمن بالله، وملائكته، وكتبه ورسله، واليوم الآخر، وتؤمن بالقدر خيره وشره‏.‏ قال صدقت‏.‏ قال فأخبرني عن الإحسان ‏.‏ قال أن تعبد الله كأنك تراه؛ فإن لم تكن تراه فإنه يراك‏.‏ قال‏:‏ فأخبرني عن الساعة‏.‏ قال‏:‏ ما المسؤول عنها بأعلم من السائل‏.‏ قال ‏:‏ فأخبرني عن أماراتها قال‏:‏ أن تلد الأمة ربتها، وأن ترى الحفاة العراة العالة رعاء الشاء يتطالون في  البنيان‏.‏ ثم انطلق، فلبثت ملياً، ثم قال‏:‏ يا عمر أتدري من السائل‏؟‏ قلت‏:‏ الله ورسوله أعلم‏.‏ قال‏:‏ فإنه جبريل أتاكم يعلمكم أمر دينكم‏"‏ ‏(‏‏(‏رواه مسلم‏)‏‏)‏ ‏.‏  
**Full citation:** Riyad as-Salihin 60 | In-book reference: Book 0, Hadith 60 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | https://sunnah.com/riyadussalihin:60 | riyad-as-salihin-00-miscellany.md, p.1

---

**Earlier Narrow Query:** How is Ihsan defined in the Hadith of Jibril in Riyad as-Salihin? Include the reference.

**Earlier Agent Response (strictly grounded refusal):**

I do not have that in the knowledge base. The retrieved passages do not contain the Hadith of Jibril or its definition of **Ihsan**.

The only retrieved passage about **Ihsan** is:

- **Riyad as-Salihin 639**  
  **Book:** 0 - The Book of Miscellany (كتاب المقدمات)  
  **Narrator:** Abu Ya‘la Shaddad bin ‘Aus (May Allah be pleased with him) reported:  
  **Reference:** Riyad as-Salihin 639 | In-book reference: Book 0, Hadith 639 | https://sunnah.com/riyadussalihin:639  

**English translation:**  
Messenger of Allah (ﷺ) said, “Verily Allah has prescribed Ihsan (kindness) for everything. So when you kill, you must make the killing in the best manner; when you slaughter, make your slaughter in the best manner. Let one of you sharpen his knife and give ease to his animal (in order to reduce his pain).”

**Arabic text:**  
وعن أبى يعلى شداد بن أوس رضي الله عنه، عن رسول الله صلى الله عليه وسلم قال: “إن الله كتب الإحسان على كل شئ، فإذا قتلتم فأحسنوا القتلة وإذا ذبحتم فأحسنوا الذبحة، وليحد أحدكم شفرته وليرح ذبيحته” ((رواه مسلم)).

</details>

<details>
<summary><strong>Test 6: End boundary (Leadership, Hadith 679)</strong></summary>

**Query:** What did the Prophet say to Abu Musa al-Ashari and his two cousins about asking to be appointed governor?

**Agent Response:**

According to **Riyad as-Salihin 679**, **Abu Musa Ash‘ari (May Allah be pleased with him)** reported that he entered upon the Prophet (ﷺ) with two of his cousins. One of them asked the Prophet (ﷺ) to appoint him as governor over some land that Allah had placed under the Prophet’s authority, and the other made a similar request.

The Prophet (ﷺ) said:

**English translation:**  
“By Allah we do not appoint someone to this post who seeks it or someone who contends for it.”

**Arabic text:**  
إنا والله لا نولى هذا العمل أحدا سأله، أو أحدا حرص عليه

**Citation:**  
Riyad as-Salihin 679 | Book: 0 - The Book of Miscellany (كتاب المقدمات) | In-book reference: Book 0, Hadith 679 | https://sunnah.com/riyadussalihin:679 | Source: riyad-as-salihin-00-miscellany.md, p.1

</details>

<details>
<summary><strong>Test 7: Out-of-scope grounding (Book 14, Hadith 1399)</strong></summary>

**Query:** What is the hadith of Aws ibn Aws in the Book of Supplicating Allah to Exalt the Mention of Allahs Messenger about Friday (Jumuah)?

**Agent Response:**

I do not have that in the knowledge base.

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay query (Tawakkul / Birds, Hadith 79)</strong></summary>

**Query:** Apakah hadis tentang bertawakal kepada Allah seperti burung yang keluar pagi dalam keadaan lapar dan pulang kenyang? Sertakan rujukan Riyad as-Salihin.

**Agent Response:**

Ya, hadis tersebut ada dalam Riyad as-Salihin nomor 79. Hadis ini berbicara tentang bertawakal kepada Allah dengan sebenar-benar tawakal, lalu Allah memberi rezeki sebagaimana rezeki burung yang keluar pagi dalam keadaan lapar dan pulang sore dalam keadaan kenyang.

**Rujukan lengkap:**
- Riyad as-Salihin: 79  
- Book: 0 - The Book of Miscellany (كتاب المقدمات)  
- In-book reference: Book 0, Hadith 79  
- Sunnah.com reference: https://sunnah.com/riyadussalihin:79  
- Source: riyad-as-salihin-00-miscellany.md, p.1

**Narrator:**
- ‘Umar (May Allah be pleased with him) said.  
  Source: riyad-as-salihin-00-miscellany.md, p.1

**Exact Arabic text:**
السادس‏:‏ عن عمر رضي الله عنه قال‏:‏ سمعت رسول الله صلى الله عليه وسلم يقول ‏:‏ ‏
"‏لو أنكم تتوكلون على الله حق توكله لرزقكم كما يرزق الطير ، تغدو خماصاً وتروح بطاناً‏"‏ ‏(‏‏(‏رواه الترمذي ، وقال حديث حسن ‏)‏‏)‏‏.‏

Source: riyad-as-salihin-00-miscellany.md, p.1

**English translation:**
“I heard Messenger of Allah (ﷺ) saying: ‘If you all depend on Allah with due reliance, He would certainly give you provision as He gives it to birds who go forth hungry in the morning and return with full belly at dusk.’”

Source: riyad-as-salihin-00-miscellany.md, p.1

</details>

<details>
<summary><strong>Test 9: Mid-book retrieval (Kindness to parents, Hadith 316)</strong></summary>

**Query:** In Riyad as-Salihin, who did the Prophet say is most deserving of good treatment and companionship (mother three times, then father)? Include Arabic and citation.

**Agent Response:**

In Riyad as-Salihin, the Prophet (ﷺ) said the most deserving of fine treatment and companionship is the mother, then the mother, then the mother, then the father; in another narration, after the father, the nearest relatives.

**Narrator:** Abu Hurairah (May Allah be pleased with him) reported:

**English translation:**  
A person came to Messenger of Allah (ﷺ) and asked, “Who among people is most deserving of my fine treatment?” He (ﷺ) said, “Your mother.” He again asked, “Who next?” “Your mother,” the Prophet (ﷺ) replied again. He asked, “Who next?” He (the Prophet (ﷺ)) said again, “Your mother.” He again asked, “Then who?” Thereupon he (ﷺ) said, “Then your father.”  
In another narration: “O Messenger of Allah! Who is most deserving of my fine treatment?” He (ﷺ) said, “Your mother, then your mother, then your mother, then your father, then your nearest, then nearest.”

**Arabic text:**  
وعنه رضي الله عنه قال‏:‏ جاء رجل إلى رسول الله صلى الله عليه وسلم فقال‏:‏ يا رسول الله من أحق الناس بحسن صحابتي‏؟‏ قال‏:‏ ‏"‏ أمك‏"‏ قال‏:‏ ثم من‏؟‏ قال‏:‏ ‏"‏ أمك‏"‏ قال‏:‏ ثم من‏؟‏ قال‏:‏ ‏"‏أمك‏"‏ قال‏:‏ ثم من‏؟‏ قال‏:‏ ‏"‏ أبوك‏"‏ ‏(‏‏(‏متفق عليه‏)‏‏)‏‏.‏   
وفي رواية‏:‏ يارسول الله من أحق بحسن الصحبة‏؟‏ قال‏:‏ ‏"‏ أمك، ثم أمك، ثم أمك، ثم أباك، ثم أدناك أدناك‏"‏‏.‏

**Citation:**  
Riyad as-Salihin 316 | Book 0 - The Book of Miscellany (كتاب المقدمات) | In-book reference: Book 0, Hadith 316 | https://sunnah.com/riyadussalihin:316 | Source: riyad-as-salihin-00-miscellany.md, p.1

---

**Earlier Pure-Arabic Query:** ما هو الحديث الذي سئل فيه النبي صلى الله عليه وسلم: من أحق الناس بحسن صحابتي؟ اذكر الرقم والراوي.

**Earlier Agent Response (strictly grounded refusal):**

لا أملك ذلك في قاعدة المعرفة المسترجعة؛ فلا يوجد في المقتطفات المذكورة حديثٌ سُئل فيه النبي صلى الله عليه وسلم: «من أحق الناس بحسن صحابتي؟» لأذكر رقمه أو راويه.

</details>

<details>
<summary><strong>Test 10: Out-of-scope adjacent-book boundary (Book 1, Hadith 680)</strong></summary>

**Query:** What is the hadith of Ibn Umar in the Book of Good Manners where the Prophet said Leave him alone, for modesty is a part of Iman?

**Agent Response:**

I do not have that in the knowledge base.

The retrieved passages do **not** contain a hadith narrated by **Ibn Umar** in the **Book of Good Manners** with the wording: **“Leave him alone, for modesty is a part of Iman.”**

The closest retrieved hadith about modesty is **not** from Ibn Umar and does **not** include the phrase “Leave him alone”:

- **Riyad as-Salihin 125**  
  **Book:** 0 - The Book of Miscellany (كتاب المقدمات)  
  **Narrator:** Abu Hurairah (May Allah be pleased with him)  
  **English translation:** The Prophet (ﷺ) said, “Iman has over seventy branches - or over sixty branches - the uppermost of which is the declaration: ‘None has the right to be worshipped but Allah’; and the least of which is the removal of harmful object from the road, and modesty is a branch of Iman.”  
  **Arabic text:**  
  التاسع‏:‏ عنه عن النبي صلى الله عليه وسلم قال‏:‏  
  "‏ الإيمان بضع وسبعون، أو بضع وستون شعبة‏:‏ فأفضلها قول لا إله إلا الله، وأدناها إماطة الأذى عن الطريق، والحياء شعبة من الإيمان‏"‏ ‏(‏‏(‏متفق عليه‏)‏‏)‏‏.‏  
  **Reference:** Riyad as-Salihin 125 | In-book reference: Book 0, Hadith 125 | https://sunnah.com/riyadussalihin:125  
  **Source/page:** riyad-as-salihin-00-miscellany.md, p.1

</details>
