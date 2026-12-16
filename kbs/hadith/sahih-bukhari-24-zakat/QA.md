# QA Report: Sahih al-Bukhari, Book 24 (Obligatory Charity Tax / Kitab al-Zakah)

- **KB ID:** `sahih-bukhari-24-zakat` (`v1.0.0`)
- **Date Tested:** 2026-12-16
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-24 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `112 / 112` chunks (`112 / 112` distinct hadiths covering `1395-1512`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Mu'adh sent to Yemen) | In Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat), what did the Prophet instruct Muadh bin Jabal when sending him to Yemen regarding Zakat? Include Arabic and citation. | Sahih al-Bukhari 1395 / 1458 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1395 and 1458 with verbatim Arabic, English, and Sunnah.com URLs |
| 2 | Half a date saves from Hell-fire | In Sahih al-Bukhari Book 24 (Zakat), what did Adi bin Hatim narrate about saving yourself from Hell-fire even by giving half a date in charity? | Sahih al-Bukhari 1417 (`'Adi bin Hatim`) | ✅ | ✅ | Retrieved 1417 with exact wording and citation |
| 3 | Seven shaded under Allah's Shade | In Sahih al-Bukhari Book 24 (Zakat), who are the seven people shaded by Allah under His Shade on the Day when there is no shade except His according to Abu Huraira? | Sahih al-Bukhari 1423 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1423 listing all 7 categories with citation |
| 4 | Upper hand better than lower hand | In Sahih al-Bukhari Book 24 (Zakat), what did the Prophet say about the upper hand being better than the lower hand? | Sahih al-Bukhari 1428 / 1429 (`Hakim bin Hizam` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 1428 and 1429 with exact explanations and citations |
| 5 | Zakat rate on irrigated land (1/10 vs 1/20) | In Sahih al-Bukhari Book 24 (Zakat), what is the Zakat rate on land irrigated by rain or natural springs versus land irrigated by watering according to Ibn Umar? | Sahih al-Bukhari 1483 (`Salim` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 1483 confirming one-tenth vs half of one-tenth |
| 6 | Ruling on buried treasure (Rikaz) | In Sahih al-Bukhari Book 24 (Zakat), what is the ruling on buried treasure (Rikaz) according to Abu Huraira? | Sahih al-Bukhari 1499 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1499 confirming Khums (one-fifth) is compulsory on Rikaz |
| 7 | End boundary (Sadaqat-ul-Fitr) | In Sahih al-Bukhari Book 24 (Zakat), what did Ibn Umar report about Sadaqat-ul-Fitr (the amount and who it is obligatory upon)? Include Arabic and citation. | Sahih al-Bukhari 1503 / 1511 / 1512 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved Ibn 'Umar narrations with verbatim Arabic, English, and URLs |
| 8 | Cross-lingual Malay (Half a date) | Dalam Sahih al-Bukhari Kitab al-Zakah (Book 24), apakah sabda Nabi tentang menyelamatkan diri daripada api neraka walaupun dengan separuh biji kurma? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1417 (`'Adi bin Hatim`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | Cross-lingual Malay (Seven shaded) | Dalam Sahih al-Bukhari Book 24, siapakah tujuh golongan yang mendapat naungan Allah pada hari tiada naungan melainkan naungan-Nya? Sertakan rujukan. | Sahih al-Bukhari 1423 (`Abu Huraira`) | ✅ | ✅ | Answered accurately in Malay listing all 7 with Arabic, English, and URL |
| 10 | Out-of-scope grounding (Book 25: Hajj) | In Sahih al-Bukhari Book 25 (Hajj / Pilgrimage), what did Umar bin Al-Khattab say when he kissed the Black Stone (Hajar al-Aswad)? | Out of scope (Book 25 not yet attached) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Mu'adh sent to Yemen, Hadiths 1395 / 1458)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat), what did the Prophet instruct Muadh bin Jabal when sending him to Yemen regarding Zakat? Include Arabic and citation.

**Agent Response:**

Based on the retrieved passages from **Sahih al-Bukhari, Book 24 - Obligatory Charity Tax (Zakat)**, the Prophet (ﷺ) instructed **Mu‘adh bin Jabal** when sending him to Yemen that **Zakat** should be taught and taken as an obligatory duty after the people respond in worship/prayer, and that it should be **taken from their wealth - from the rich/wealthy among them - and given/returned to the poor among them**. He was also instructed to **avoid taking the best/most valuable property of the people**, and in one report to **fear the invocation of the oppressed**.

---

## 1. Sahih al-Bukhari 1458 - Instruction to Mu‘adh: Zakat is obligatory, taken from wealth and returned to the poor; avoid the best property

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1458 | In-book reference: Book 24, Hadith 60 | https://sunnah.com/bukhari:1458 | Source: `sahih-bukhari-24-zakat.md, p.1`

### English translation
Narrated Ibn `Abbas:  
When Allah's Messenger (ﷺ) sent Mu`adh to Yemen, he said (to him), "YOU are going to people of a (Divine) Book. First of all invite them to worship Allah (alone) and when they come to know Allah, inform them that Allah has enjoined on them, five prayers in every day and night; and if they start offering these prayers, inform them that Allah has enjoined on them, the Zakat. And it is to be taken from the rich amongst them and given to the poor amongst them; and if they obey you in that, take Zakat from them and avoid (don't take) the best property of the people as Zakat

### Arabic text
حَدَّثَنَا أُمَيَّةُ بْنُ بِسْطَامٍ، حَدَّثَنَا يَزِيدُ بْنُ زُرَيْعٍ، حَدَّثَنَا رَوْحُ بْنُ الْقَاسِمِ، عَنْ إِسْمَاعِيلَ بْنِ أُمَيَّةَ، عَنْ يَحْيَى بْنِ عَبْدِ اللَّهِ بْنِ صَيْفِيٍّ، عَنْ أَبِي مَعْبَدٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم لَمَّا بَعَثَ مُعَاذًا ـ رضى الله عنه ـ عَلَى الْيَمَنِ قَالَ ‏ "‏ إِنَّكَ تَقْدَمُ عَلَى قَوْمٍ أَهْلِ كِتَابٍ، فَلْيَكُنْ أَوَّلَ مَا تَدْعُوهُمْ إِلَيْهِ عِبَادَةُ اللَّهِ، فَإِذَا عَرَفُوا اللَّهَ فَأَخْبِرْهُمْ أَنَّ اللَّهَ قَدْ فَرَضَ عَلَيْهِمْ خَمْسَ صَلَوَاتٍ فِي يَوْمِهِمْ وَلَيْلَتِهِمْ، فَإِذَا فَعَلُوا، فَأَخْبِرْهُمْ أَنَّ اللَّهَ فَرَضَ عَلَيْهُمْ زَكَاةً ‏{‏تُؤْخَذُ‏}‏ مِنْ أَمْوَالِهِمْ وَتُرَدُّ عَلَى فُقَرَائِهِمْ، فَإِذَا أَطَاعُوا بِهَا فَخُذْ مِنْهُمْ، وَتَوَقَّ كَرَائِمَ أَمْوَالِ النَّاسِ ‏"‏‏.‏

---

## 2. Sahih al-Bukhari 1395 - Instruction to Mu‘adh: teach Zakat after prayer; taken from wealthy and given to poor

**Narrator:** Narrated Ibn `Abbas  
**Reference:** Sahih al-Bukhari 1395 | In-book reference: Book 24, Hadith 1 | https://sunnah.com/bukhari:1395 | Source: `sahih-bukhari-24-zakat.md, p.1`

### English translation
Narrated Ibn `Abbas:  
The Prophet (ﷺ) sent Mu`adh to Yemen and said, "Invite the people to testify that none has the right to be worshipped but Allah and I am Allah's Messenger (ﷺ), and if they obey you to do so, then teach them that Allah has enjoined on them five prayers in every day and night (in twenty-four hours), and if they obey you to do so, then teach them that Allah has made it obligatory for them to pay the Zakat from their property and it is to be taken from the wealthy among them and given to the poor

### Arabic text
حَدَّثَنَا أَبُو عَاصِمٍ الضَّحَّاكُ بْنُ مَخْلَدٍ، عَنْ زَكَرِيَّاءَ بْنِ إِسْحَاقَ، عَنْ يَحْيَى بْنِ عَبْدِ اللَّهِ بْنِ صَيْفِيٍّ، عَنْ أَبِي مَعْبَدٍ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم بَعَثَ مُعَاذًا ـ رضى الله عنه ـ إِلَى الْيَمَنِ فَقَالَ ‏ "‏ ادْعُهُمْ إِلَى شَهَادَةِ أَنْ لاَ إِلَهَ إِلاَّ اللَّهُ، وَأَنِّي رَسُولُ اللَّهِ، فَإِنْ هُمْ أَطَاعُوا لِذَلِكَ فَأَعْلِمْهُمْ أَنَّ اللَّهَ قَدِ افْتَرَضَ عَلَيْهِمْ خَمْسَ صَلَوَاتٍ فِي كُلِّ يَوْمٍ وَلَيْلَةٍ، فَإِنْ هُمْ أَطَاعُوا لِذَلِكَ فَأَعْلِمْهُمْ أَنَّ اللَّهَ افْتَرَضَ عَلَيْهِمْ صَدَقَةً فِي أَمْوَالِهِمْ، تُؤْخَذُ مِنْ أَغْنِيَائِهِمْ وَتُرَدُّ عَلَى فُقَرَائِهِمْ ‏"‏‏.‏

---

## 3. Sahih al-Bukhari 1496 - Instruction specifically named to Mu‘adh bin Jabal: Zakat from rich to poor; avoid best possessions; fear the oppressed person’s invocation

**Narrator:** Narrated Abu Ma`bad  
**Reference:** Sahih al-Bukhari 1496 | In-book reference: Book 24, Hadith 96 | https://sunnah.com/bukhari:1496 | Source: `sahih-bukhari-24-zakat.md, p.1`

### English translation
Narrated Abu Ma`bad:  
(the slave of Ibn `Abbas) Allah's Messenger (ﷺ) said to Mu`adh when he sent him to Yemen, "You will go to the people of the Scripture. So, when you reach there, invite them to testify that none has the right to be worshipped but Allah, and that Muhammad is His Apostle. And if they obey you in that, tell them that Allah has enjoined on them five prayers in each day and night. And if they obey you in that tell them that Allah has made it obligatory on them to pay the Zakat which will be taken from the rich among them and given to the poor among them. If they obey you in that, then avoid taking the best of their possessions, and be afraid of the curse of an oppressed person because there is no screen between his invocation and Allah

### Arabic text
حَدَّثَنَا مُحَمَّدٌ، أَخْبَرَنَا عَبْدُ اللَّهِ، أَخْبَرَنَا زَكَرِيَّاءُ بْنُ إِسْحَاقَ، عَنْ يَحْيَى بْنِ عَبْدِ اللَّهِ بْنِ صَيْفِيٍّ، عَنْ أَبِي مَعْبَدٍ، مَوْلَى ابْنِ عَبَّاسٍ عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم لِمُعَاذِ بْنِ جَبَلٍ حِينَ بَعَثَهُ إِلَى الْيَمَنِ ‏ "‏ إِنَّكَ سَتَأْتِي قَوْمًا أَهْلَ كِتَابٍ، فَإِذَا جِئْتَهُمْ فَادْعُهُمْ إِلَى أَنْ يَشْهَدُوا أَنْ لاَ إِلَهَ إِلاَّ اللَّهُ وَأَنَّ مُحَمَّدًا رَسُولُ اللَّهِ، فَإِنْ هُمْ أَطَاعُوا لَكَ بِذَلِكَ، فَأَخْبِرْهُمْ أَنَّ اللَّهَ قَدْ فَرَضَ عَلَيْهِمْ خَمْسَ صَلَوَاتٍ فِي كُلِّ يَوْمٍ وَلَيْلَةٍ، فَإِنْ هُمْ أَطَاعُوا لَكَ بِذَلِكَ فَأَخْبِرْهُمْ أَنَّ اللَّهَ قَدْ فَرَضَ عَلَيْهِمْ صَدَقَةً تُؤْخَذُ مِنْ أَغْنِيَائِهِمْ فَتُرَدُّ عَلَى فُقَرَائِهِمْ، فَإِنْ هُمْ أَطَاعُوا لَكَ بِذَلِكَ فَإِيَّاكَ وَكَرَائِمَ أَمْوَالِهِمْ، وَاتَّقِ دَعْوَةَ الْمَظْلُومِ، فَإِنَّهُ لَيْسَ بَيْنَهُ وَبَيْنَ اللَّهِ حِجَابٌ ‏"‏‏.‏

---

## Summary of the Zakat-related instruction

From the retrieved hadiths, the Prophet (ﷺ) instructed Mu‘adh bin Jabal, when sending him to Yemen, that regarding Zakat:

1. **Zakat is obligatory from their wealth/property**  
   - Sahih al-Bukhari 1458, Book 24, Hadith 60, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1395, Book 24, Hadith 1, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1496, Book 24, Hadith 96, `sahih-bukhari-24-zakat.md, p.1`

2. **It is to be taken from the rich/wealthy among them**  
   - Sahih al-Bukhari 1458, Book 24, Hadith 60, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1395, Book 24, Hadith 1, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1496, Book 24, Hadith 96, `sahih-bukhari-24-zakat.md, p.1`

3. **It is to be given/returned to the poor among them**  
   - Sahih al-Bukhari 1458, Book 24, Hadith 60, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1395, Book 24, Hadith 1, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1496, Book 24, Hadith 96, `sahih-bukhari-24-zakat.md, p.1`

4. **If they obey, take Zakat from them**  
   - Sahih al-Bukhari 1458, Book 24, Hadith 60, `sahih-bukhari-24-zakat.md, p.1`

5. **Avoid taking the best/most valuable property of the people**  
   - Sahih al-Bukhari 1458, Book 24, Hadith 60, `sahih-bukhari-24-zakat.md, p.1`  
   - Sahih al-Bukhari 1496, Book 24, Hadith 96, `sahih-bukhari-24-zakat.md, p.1`

6. **Fear the invocation of the oppressed person, because there is no screen between it and Allah**  
   - Sahih al-Bukhari 1496, Book 24, Hadith 96, `sahih-bukhari-24-zakat.md, p.1`

</details>

<details>
<summary><strong>Test 2: Half a date saves from Hell-fire (Hadith 1417)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), what did Adi bin Hatim narrate about saving yourself from Hell-fire even by giving half a date in charity?

**Agent Response:**

According to the retrieved passages from Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat), `Adi bin Hatim narrated that the Prophet (ﷺ) commanded people to protect themselves from Hell-fire even by giving half a date-fruit in charity.

## 1) Short narration - Sahih al-Bukhari 1417

**Narrator:** Narrated `Adi bin Hatim heard the Prophet (ﷺ) saying:  
**Reference:** Sahih al-Bukhari 1417 | In-book reference: Book 24, Hadith 21 | https://sunnah.com/bukhari:1417 | Source: sahih-bukhari-24-zakat.md, p.1

**English translation:**
> Narrated `Adi bin Hatim heard the Prophet (ﷺ) saying:"Save yourself from Hell-fire even by giving half a date-fruit in charity

**Arabic text:**
> حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا شُعْبَةُ، عَنْ أَبِي إِسْحَاقَ، قَالَ سَمِعْتُ عَبْدَ اللَّهِ بْنَ مَعْقِلٍ، قَالَ سَمِعْتُ عَدِيَّ بْنَ حَاتِمٍ ـ رضى الله عنه ـ قَالَ سَمِعْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُ ‏ "‏ اتَّقُوا النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ ‏"‏‏.‏

## 2) Longer narration - Sahih al-Bukhari 1413

**Narrator:** Narrated `Adi bin Hatim:  
**Reference:** Sahih al-Bukhari 1413 | In-book reference: Book 24, Hadith 17 | https://sunnah.com/bukhari:1413 | Source: sahih-bukhari-24-zakat.md, p.1

**English translation:**
> Narrated `Adi bin Hatim:While I was sitting with Allah's Messenger (ﷺ) two persons came to him; one of them complained about his poverty and the other complained about the prevalence of robberies. Allah's Messenger (ﷺ) said, "As regards stealing and robberies, there will shortly come a time when a caravan will go to Mecca (from Medina) without any guard. And regarding poverty, The Hour (Day of Judgment) will not be established till one of you wanders about with his object of charity and will not find anybody to accept it And (no doubt) each one of you will stand in front of Allah and there will be neither a curtain nor an interpreter between him and Allah, and Allah will ask him, 'Did not I give you wealth?' He will reply in the affirmative. Allah will further ask, 'Didn't I send a messenger to you?' And again that person will reply in the affirmative Then he will look to his right and he will see nothing but Hell-fire, and then he will look to his left and will see nothing but Hell-fire. And so, any (each one) of you should save himself from the fire even by giving half of a date-fruit (in charity). And if you do not find a half date-fruit, then (you can do it through saying) a good pleasant word (to your brethren). (See Hadith No. 793 Vol)

**Arabic text:**
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، حَدَّثَنَا أَبُو عَاصِمٍ النَّبِيلُ، أَخْبَرَنَا سَعْدَانُ بْنُ بِشْرٍ، حَدَّثَنَا أَبُو مُجَاهِدٍ، حَدَّثَنَا مُحِلُّ بْنُ خَلِيفَةَ الطَّائِيُّ، قَالَ سَمِعْتُ عَدِيَّ بْنَ حَاتِمٍ ـ رضى الله عنه ـ يَقُولُ كُنْتُ عِنْدَ رَسُولِ اللَّهِ صلى الله عليه وسلم فَجَاءَهُ رَجُلاَنِ أَحَدُهُمَا يَشْكُو الْعَيْلَةَ، وَالآخَرُ يَشْكُو قَطْعَ السَّبِيلِ، فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ أَمَّا قَطْعُ السَّبِيلِ فَإِنَّهُ لاَ يَأْتِي عَلَيْكَ إِلاَّ قَلِيلٌ حَتَّى تَخْرُجَ الْعِيرُ إِلَى مَكَّةَ بِغَيْرِ خَفِيرٍ، وَأَمَّا الْعَيْلَةُ فَإِنَّ السَّاعَةَ لاَ تَقُومُ حَتَّى يَطُوفَ أَحَدُكُمْ بِصَدَقَتِهِ لاَ يَجِدُ مَنْ يَقْبَلُهَا مِنْهُ، ثُمَّ لَيَقِفَنَّ أَحَدُكُمْ بَيْنَ يَدَىِ اللَّهِ لَيْسَ بَيْنَهُ وَبَيْنَهُ حِجَابٌ وَلاَ تُرْجُمَانٌ يُتَرْجِمُ لَهُ، ثُمَّ لَيَقُولَنَّ لَهُ أَلَمْ أُوتِكَ مَالاً فَلَيَقُولَنَّ بَلَى‏.‏ ثُمَّ لَيَقُولَنَّ أَلَمْ أُرْسِلْ إِلَيْكَ رَسُولاً فَلَيَقُولَنَّ بَلَى‏.‏ فَيَنْظُرُ عَنْ يَمِينِهِ فَلاَ يَرَى إِلاَّ النَّارَ، ثُمَّ يَنْظُرُ عَنْ شِمَالِهِ فَلاَ يَرَى إِلاَّ النَّارَ، فَلْيَتَّقِيَنَّ أَحَدُكُمُ النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ، فَإِنْ لَمْ يَجِدْ فَبِكَلِمَةٍ طَيِّبَةٍ ‏"‏‏.‏

</details>

<details>
<summary><strong>Test 3: Seven shaded under Allah's Shade (Hadith 1423)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), who are the seven people shaded by Allah under His Shade on the Day when there is no shade except His according to Abu Huraira?

**Agent Response:**

According to Abu Huraira in **Sahih al-Bukhari Book 24 (Obligatory Charity Tax / Zakat)**, the seven people shaded by Allah under His Shade on the Day when there is no shade except His are:

1. **a just ruler**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

2. **a young man who has been brought up in the worship of Allah, i.e. worships Allah Alone sincerely from his childhood**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

3. **a man whose heart is attached to the mosque, i.e. who offers the five compulsory congregational prayers in the mosque**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

4. **two persons who love each other only for Allah’s sake and they meet and part in Allah’s cause only**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

5. **a man who refuses the call of a charming woman of noble birth for illegal sexual intercourse with her and says: I am afraid of Allah**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

6. **a person who practices charity so secretly that his left hand does not know what his right hand has given, i.e. nobody knows how much he has given in charity**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

7. **a person who remembers Allah in seclusion and his eyes get flooded with tears**  
   Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

**Narrator:** Abu Huraira  
**Reference:** Sahih al-Bukhari 1423 | In-book reference: Book 24, Hadith 27 | https://sunnah.com/bukhari:1423 | sahih-bukhari-24-zakat.md, p.1

**Exact Arabic text:**

```text
حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي خُبَيْبُ بْنُ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ سَبْعَةٌ يُظِلُّهُمُ اللَّهُ تَعَالَى فِي ظِلِّهِ يَوْمَ لاَ ظِلَّ إِلاَّ ظِلُّهُ إِمَامٌ عَدْلٌ، وَشَابٌّ نَشَأَ فِي عِبَادَةِ اللَّهِ، وَرَجُلٌ قَلْبُهُ مُعَلَّقٌ فِي الْمَسَاجِدِ، وَرَجُلاَنِ تَحَابَّا فِي اللَّهِ اجْتَمَعَا عَلَيْهِ وَتَفَرَّقَا عَلَيْهِ، وَرَجُلٌ دَعَتْهُ امْرَأَةٌ ذَاتُ مَنْصِبٍ وَجَمَالٍ فَقَالَ إِنِّي أَخَافُ اللَّهَ، وَرَجُلٌ تَصَدَّقَ بِصَدَقَةٍ فَأَخْفَاهَا حَتَّى لاَ تَعْلَمَ شِمَالُهُ مَا تُنْفِقُ يَمِينُهُ، وَرَجُلٌ ذَكَرَ اللَّهَ خَالِيًا فَفَاضَتْ عَيْنَاهُ ‏"‏‏.‏
```

Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

**Exact English translation:**

```text
Narrated Abu Huraira:The Prophet (ﷺ) said, "Seven people will be shaded by Allah under His shade on the day when there will be no shade except His. They are: [1] a just ruler; [2] a young man who has been brought up in the worship of Allah, (i.e. worship Allah (Alone) sincerely from his childhood), [3] a man whose heart is attached to the mosque (who offers the five compulsory congregational prayers in the mosque); [4] two persons who love each other only for Allah's sake and they meet and part in Allah's cause only; [5] a man who refuses the call of a charming woman of noble birth for an illegal sexual intercourse with her and says: I am afraid of Allah; [6] a person who practices charity so secretly that his left hand does not know what his right hand has given (i.e. nobody knows how much he has given in charity). [7] a person who remembers Allah in seclusion and his eyes get flooded with tears
```

Source: Sahih al-Bukhari 1423 | Book 24, Hadith 27 | sahih-bukhari-24-zakat.md, p.1

</details>

<details>
<summary><strong>Test 4: Upper hand better than lower hand (Hadiths 1428 / 1429)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), what did the Prophet say about the upper hand being better than the lower hand?

**Agent Response:**

In **Sahih al-Bukhari, Book 24 - Obligatory Charity Tax (Zakat) (كتاب الزكاة)**, the Prophet ﷺ said about “the upper hand” and “the lower hand” as follows:

---

### 1) Sahih al-Bukhari 1429  
**Narrator:** Narrated Ibn `Umar  
**Reference:** Sahih al-Bukhari 1429 | In-book reference: Book 24, Hadith 32 | https://sunnah.com/bukhari:1429  
**Source/page:** `sahih-bukhari-24-zakat.md, p.1`

**English translation:**  
Narrated Ibn `Umar:  
I heard Allah's Messenger (ﷺ) while he was on the pulpit speaking about charity, to abstain from asking others for some financial help and about begging others, saying,  
**"The upper hand is better than the lower hand. The upper hand is that of the giver and the lower (hand) is that of the beggar"**  
(`sahih-bukhari-24-zakat.md, p.1`)

**Exact Arabic text:**  
حَدَّثَنَا أَبُو النُّعْمَانِ، قَالَ حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، عَنْ أَيُّوبَ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ سَمِعْتُ النَّبِيَّ صلى الله عليه وسلم ح‏.‏ وَحَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنْ نَافِعٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ وَهُوَ عَلَى الْمِنْبَرِ، وَذَكَرَ الصَّدَقَةَ وَالتَّعَفُّفَ وَالْمَسْأَلَةَ ‏ "‏ الْيَدُ الْعُلْيَا خَيْرٌ مِنَ الْيَدِ السُّفْلَى، فَالْيَدُ الْعُلْيَا هِيَ الْمُنْفِقَةُ، وَالسُّفْلَى هِيَ السَّائِلَةُ ‏"‏‏.‏  
(`sahih-bukhari-24-zakat.md, p.1`)

---

### 2) Sahih al-Bukhari 1428  
**Narrator:** Narrated Hakim bin Hizam  
**Reference:** Sahih al-Bukhari 1428 | In-book reference: Book 24, Hadith 31 | https://sunnah.com/bukhari:1428  
**Source/page:** `sahih-bukhari-24-zakat.md, p.1`

**English translation:**  
Narrated Hakim bin Hizam:  
The Prophet (ﷺ) said,  
**"The upper hand is better than the lower hand (i.e. he who gives in charity is better than him who takes it). One should start giving first to his dependents. And the best object of charity is that which is given by a wealthy person (from the money which is left after his expenses). And whoever abstains from asking others for some financial help, Allah will give him and save him from asking others, Allah will make him self-sufficient"**  
(`sahih-bukhari-24-zakat.md, p.1`)

**Exact Arabic text:**  
حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، حَدَّثَنَا وُهَيْبٌ، حَدَّثَنَا هِشَامٌ، عَنْ أَبِيهِ، عَنْ حَكِيمِ بْنِ حِزَامٍ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ الْيَدُ الْعُلْيَا خَيْرٌ مِنَ الْيَدِ السُّفْلَى، وَابْدَأْ بِمَنْ تَعُولُ، وَخَيْرُ الصَّدَقَةِ عَنْ ظَهْرِ غِنًى، وَمَنْ يَسْتَعْفِفْ يُعِفَّهُ اللَّهُ، وَمَنْ يَسْتَغْنِ يُغْنِهِ اللَّهُ ‏"‏‏.‏ وَعَنْ وُهَيْبٍ، قَالَ أَخْبَرَنَا هِشَامٌ، عَنْ أَبِيهِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ بِهَذَا‏.‏  
(`sahih-bukhari-24-zakat.md, p.1`)

---

**Summary from the retrieved passages:**  
The Prophet ﷺ said that **“the upper hand is better than the lower hand,”** explaining in **Bukhari 1429** that **the upper hand is the giver’s hand and the lower hand is the beggar’s hand** (`sahih-bukhari-24-zakat.md, p.1`). In **Bukhari 1428**, he also said the upper hand is better and added guidance about giving charity, starting with dependents, giving from wealth, and avoiding begging (`sahih-bukhari-24-zakat.md, p.1`).

</details>

<details>
<summary><strong>Test 5: Zakat rate on irrigated land (Hadith 1483)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), what is the Zakat rate on land irrigated by rain or natural springs versus land irrigated by watering according to Ibn Umar?

**Agent Response:**

According to **Sahih al-Bukhari Book 24 (Zakat), Hadith 1483**, narrated by **Salim bin `Abdullah from his father** - i.e. **Abdullah bin `Umar (Ibn `Umar)** - the Zakat rate on land yield is:

1. **Land irrigated by rain or by natural springs/water channels**: **one-tenth (Ushr)**  
2. **Land irrigated by watering/labor (described in the English translation as “irrigated by the well”)**: **half of one-tenth (one-twentieth)**

**Arabic text:**  
حَدَّثَنَا سَعِيدُ بْنُ أَبِي مَرْيَمَ، حَدَّثَنَا عَبْدُ اللَّهِ بْنُ وَهْبٍ، قَالَ أَخْبَرَنِي يُونُسُ بْنُ يَزِيدَ، عَنِ الزُّهْرِيِّ، عَنْ سَالِمِ بْنِ عَبْدِ اللَّهِ، عَنْ أَبِيهِ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ فِيمَا سَقَتِ السَّمَاءُ وَالْعُيُونُ أَوْ كَانَ عَثَرِيًّا الْعُشْرُ، وَمَا سُقِيَ بِالنَّضْحِ نِصْفُ الْعُشْرِ ‏"‏‏.‏

**English translation:**  
Narrated Salim bin `Abdullah from his father: The Prophet (ﷺ) said, "On a land irrigated by rain water or by natural water channels or if the land is wet due to a near by water channel Ushr (i.e. one-tenth) is compulsory (as Zakat); and on the land irrigated by the well, half of an Ushr (i.e. one-twentieth) is compulsory (as Zakat on the yield of the land)."

**Reference:** Sahih al-Bukhari 1483 | In-book reference: Book 24, Hadith 83 | https://sunnah.com/bukhari:1483 | (sahih-bukhari-24-zakat.md, p.1)

The same entry also contains the Arabic note:  
قَالَ أَبُو عَبْدِ اللَّهِ هَذَا تَفْسِيرُ الأَوَّلِ لأَنَّهُ لَمْ يُوَقِّتْ فِي الأَوَّلِ ـ يَعْنِي حَدِيثَ ابْنِ عُمَرَ  
which identifies the related unspecified hadith as the hadith of **Ibn `Umar**.

</details>

<details>
<summary><strong>Test 6: Ruling on buried treasure / Rikaz (Hadith 1499)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), what is the ruling on buried treasure (Rikaz) according to Abu Huraira?

**Agent Response:**

According to the retrieved passage from Sahih al-Bukhari, Book 24 (Zakat), the ruling on buried treasure (Rikaz) narrated by Abu Huraira is that **Khumus is compulsory on Rikaz**.

**Exact Arabic text:**  
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ سَعِيدِ بْنِ الْمُسَيَّبِ، وَعَنْ أَبِي سَلَمَةَ بْنِ عَبْدِ الرَّحْمَنِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ الْعَجْمَاءُ جُبَارٌ، وَالْبِئْرُ جُبَارٌ، وَالْمَعْدِنُ جُبَارٌ، **وَفِي الرِّكَازِ الْخُمُسُ** ‏"‏‏.‏

**English translation:**  
> Narrated Abu Huraira: Allah's Messenger (ﷺ) said, "There is no compensation for one killed or wounded by an animal or by falling in a well, or because of working in mines; but **Khumus is compulsory on Rikaz**."

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1499  
**In-book reference:** Book 24, Hadith 99  
**Source:** Sahih al-Bukhari 1499 | https://sunnah.com/bukhari:1499  
**Page in retrieved knowledge:** sahih-bukhari-24-zakat.md, p.1

</details>

<details>
<summary><strong>Test 7: End boundary (Sadaqat-ul-Fitr, Hadiths 1503 / 1511 / 1512)</strong></summary>

**Query:** In Sahih al-Bukhari Book 24 (Zakat), what did Ibn Umar report about Sadaqat-ul-Fitr (the amount and who it is obligatory upon)? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 24 (Obligatory Charity Tax / Zakat)**, **Ibn `Umar** reported that **Sadaqat-ul-Fitr** was made obligatory as **one Sa‘ of barley or one Sa‘ of dates**, and that it was obligatory on **the young and the old, the free and the slaves**.

### Direct report using the term “Sadaqat-ul-Fitr”

**Narrator:** Ibn `Umar  
**Hadith number:** Sahih al-Bukhari 1512  
**In-book reference:** Book 24, Hadith 112  
**Reference:** https://sunnah.com/bukhari:1512  
**Source page:** `sahih-bukhari-24-zakat.md, p.1`

**Arabic:**

> حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي نَافِعٌ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنه ـ قَالَ فَرَضَ رَسُولُ اللَّهِ صلى الله عليه وسلم صَدَقَةَ الْفِطْرِ صَاعًا مِنْ شَعِيرٍ، أَوْ صَاعًا مِنْ تَمْرٍ عَلَى الصَّغِيرِ وَالْكَبِيرِ وَالْحُرِّ وَالْمَمْلُوكِ‏.‏

**English translation:**

> Narrated Ibn `Umar: Allah's Messenger (ﷺ) has made Sadaqat-ul-Fitr obligatory, (and it was), either one Sa' of barley or one Sa' of dates (and its payment was obligatory) on young and old people, and on free men as well as on slaves

---

### Related Ibn `Umar reports in the same Book 24

Ibn `Umar also reported that the obligation included **male and female Muslims**, and that it was to be paid **before the people went out for the `Id prayer**.

#### 1) Sahih al-Bukhari 1504

**Narrator:** Ibn `Umar  
**Hadith number:** Sahih al-Bukhari 1504  
**In-book reference:** Book 24, Hadith 104  
**Reference:** https://sunnah.com/bukhari:1504  
**Source page:** `sahih-bukhari-24-zakat.md, p.1`

**Arabic:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم فَرَضَ زَكَاةَ الْفِطْرِ صَاعًا مِنْ تَمْرٍ، أَوْ صَاعًا مِنْ شَعِيرٍ، عَلَى كُلِّ حُرٍّ أَوْ عَبْدٍ، ذَكَرٍ أَوْ أُنْثَى، مِنَ الْمُسْلِمِينَ‏.‏

**English translation:**

> Narrated Ibn `Umar: Allah's Messenger (ﷺ) made it incumbent on all the slave or free Muslims, male or female, to pay one Sa' of dates or barley as Zakat-ul-Fitr

---

#### 2) Sahih al-Bukhari 1503

**Narrator:** Ibn `Umar  
**Hadith number:** Sahih al-Bukhari 1503  
**In-book reference:** Book 24, Hadith 103  
**Reference:** https://sunnah.com/bukhari:1503  
**Source page:** `sahih-bukhari-24-zakat.md, p.1`

**Arabic:**

> حَدَّثَنَا يَحْيَى بْنُ مُحَمَّدِ بْنِ السَّكَنِ، حَدَّثَنَا مُحَمَّدُ بْنُ جَهْضَمٍ، حَدَّثَنَا إِسْمَاعِيلُ بْنُ جَعْفَرٍ، عَنْ عُمَرَ بْنِ نَافِعٍ، عَنْ أَبِيهِ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ فَرَضَ رَسُولُ اللَّهِ صلى الله عليه وسلم زَكَاةَ الْفِطْرِ صَاعًا مِنْ تَمْرٍ، أَوْ صَاعًا مِنْ شَعِيرٍ عَلَى الْعَبْدِ وَالْحُرِّ، وَالذَّكَرِ وَالأُنْثَى، وَالصَّغِيرِ وَالْكَبِيرِ مِنَ الْمُسْلِمِينَ، وَأَمَرَ بِهَا أَنْ تُؤَدَّى قَبْلَ خُرُوجِ النَّاسِ إِلَى الصَّلاَةِ‏.‏

**English translation:**

> Narrated Ibn `Umar: Allah's Messenger (ﷺ) enjoined the payment of one Sa' of dates or one Sa' of barley as Zakat-ul-Fitr on every Muslim slave or free, male or female, young or old, and he ordered that it be paid before the people went out to offer the `Id prayer. (One Sa' = 3 Kilograms approx)

---

#### 3) Sahih al-Bukhari 1511 - Ibn `Umar’s statement reported through Nafi`

**Narrator:** Nafi`  
**Content:** Ibn `Umar said  
**Hadith number:** Sahih al-Bukhari 1511  
**In-book reference:** Book 24, Hadith 111  
**Reference:** https://sunnah.com/bukhari:1511  
**Source page:** `sahih-bukhari-24-zakat.md, p.1`

**Arabic:**

> حَدَّثَنَا أَبُو النُّعْمَانِ، حَدَّثَنَا حَمَّادُ بْنُ زَيْدٍ، حَدَّثَنَا أَيُّوبُ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ فَرَضَ النَّبِيُّ صلى الله عليه وسلم صَدَقَةَ الْفِطْرِ ـ أَوْ قَالَ رَمَضَانَ ـ عَلَى الذَّكَرِ وَالأُنْثَى، وَالْحُرِّ وَالْمَمْلُوكِ، صَاعًا مِنْ تَمْرٍ أَوْ صَاعًا مِنْ شَعِيرٍ، فَعَدَلَ النَّاسُ بِهِ نِصْفَ صَاعٍ مِنْ بُرٍّ‏.‏ فَكَانَ ابْنُ عُمَرَ ـ رضى الله عنهما ـ يُعْطِي التَّمْرَ، فَأَعْوَزَ أَهْلُ الْمَدِينَةِ مِنَ التَّمْرِ فَأَعْطَى شَعِيرًا، فَكَانَ ابْنُ عُمَرَ يُعْطِي عَنِ الصَّغِيرِ وَالْكَبِيرِ، حَتَّى إِنْ كَانَ يُعْطِي عَنْ بَنِيَّ، وَكَانَ ابْنُ عُمَرَ ـ رضى الله عنهما ـ يُعْطِيهَا الَّذِينَ يَقْبَلُونَهَا، وَكَانُوا يُعْطُونَ قَبْلَ الْفِطْرِ بِيَوْمٍ أَوْ يَوْمَيْنِ‏.‏

**English translation:**

> Narrated Nafi`: Ibn `Umar said, "The Prophet (ﷺ) made incumbent on every male or female, free man or slave, the payment of one Sa' of dates or barley as Sadaqat-ul-Fitr (or said Sadaqa-Ramadan)." The people then substituted half Sa' of wheat for that. Ibn `Umar used to give dates (as Sadaqat-ul-Fitr). Once there was scarcity of dates in Medina and Ibn `Umar gave barley. 'And Ibn `Umar used to give Sadaqat-ul- Fitr for every young and old person. He even used to give on behalf of my children. Ibn `Umar used to give Sadaqat-ul-Fitr to those who had been officially appointed for its collection. People used to give Sadaqat-ul-Fitr (even) a day or two before the `Id

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (Half a date, Hadith 1417)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Zakah (Book 24), apakah sabda Nabi tentang menyelamatkan diri daripada api neraka walaupun dengan separuh biji kurma? Sertakan teks Arab dan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari, Kitab 24 - Obligatory Charity Tax (Zakat) (كتاب الزكاة)**, sabda Nabi ﷺ tentang menyelamatkan diri dari api neraka walaupun dengan separuh biji kurma terdapat dalam hadis riwayat **`Adi bin Hatim**.

### 1) Hadis Sahih al-Bukhari 1417
- **Rujukan:** Sahih al-Bukhari 1417 | In-book reference: Book 24, Hadith 21 | https://sunnah.com/bukhari:1417  
- **Narrator:** Narrated `Adi bin Hatim heard the Prophet (ﷺ) saying  
- **English translation:**  
  "Save yourself from Hell-fire even by giving half a date-fruit in charity"  
- **Teks Arab:**  
  حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، حَدَّثَنَا شُعْبَةُ، عَنْ أَبِي إِسْحَاقَ، قَالَ سَمِعْتُ عَبْدَ اللَّهِ بْنَ مَعْقِلٍ، قَالَ سَمِعْتُ عَدِيَّ بْنَ حَاتِمٍ ـ رضى الله عنه ـ قَالَ سَمِعْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم يَقُولُ ‏ "‏ اتَّقُوا النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ ‏"‏‏.‏  
- **Sumber halaman:** sahih-bukhari-24-zakat.md, p.1

### 2) Hadis Sahih al-Bukhari 1413 (versi lebih panjang)
- **Rujukan:** Sahih al-Bukhari 1413 | In-book reference: Book 24, Hadith 17 | https://sunnah.com/bukhari:1413  
- **Narrator:** Narrated `Adi bin Hatim  
- **English translation (bagian yang relevan):**  
  "And so, any (each one) of you should save himself from the fire even by giving half of a date-fruit (in charity). And if you do not find a half date-fruit, then (you can do it through saying) a good pleasant word (to your brethren)."  
- **Teks Arab:**  
  حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، حَدَّثَنَا أَبُو عَاصِمٍ النَّبِيلُ، أَخْبَرَنَا سَعْدَانُ بْنُ بِشْرٍ، حَدَّثَنَا أَبُو مُجَاهِدٍ، حَدَّثَنَا مُحِلُّ بْنُ خَلِيفَةَ الطَّائِيُّ، قَالَ سَمِعْتُ عَدِيَّ بْنَ حَاتِمٍ ـ رضى الله عنه ـ يَقُولُ كُنْتُ عِنْدَ رَسُولِ اللَّهِ صلى الله عليه وسلم فَجَاءَهُ رَجُلاَنِ أَحَدُهُمَا يَشْكُو الْعَيْلَةَ، وَالآخَرُ يَشْكُو قَطْعَ السَّبِيلِ، فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ أَمَّا قَطْعُ السَّبِيلِ فَإِنَّهُ لاَ يَأْتِي عَلَيْكَ إِلاَّ قَلِيلٌ حَتَّى تَخْرُجَ الْعِيرُ إِلَى مَكَّةَ بِغَيْرِ خَفِيرٍ، وَأَمَّا الْعَيْلَةُ فَإِنَّ السَّاعَةَ لاَ تَقُومُ حَتَّى يَطُوفَ أَحَدُكُمْ بِصَدَقَتِهِ لاَ يَجِدُ مَنْ يَقْبَلُهَا مِنْهُ، ثُمَّ لَيَقِفَنَّ أَحَدُكُمْ بَيْنَ يَدَىِ اللَّهِ لَيْسَ بَيْنَهُ وَبَيْنَهُ حِجَابٌ وَلاَ تُرْجُمَانٌ يُتَرْجِمُ لَهُ، ثُمَّ لَيَقُولَنَّ لَهُ أَلَمْ أُوتِكَ مَالاً فَلَيَقُولَنَّ بَلَى‏.‏ ثُمَّ لَيَقُولَنَّ أَلَمْ أُرْسِلْ إِلَيْكَ رَسُولاً فَلَيَقُولَنَّ بَلَى‏.‏ فَيَنْظُرُ عَنْ يَمِينِهِ فَلاَ يَرَى إِلاَّ النَّارَ، ثُمَّ يَنْظُرُ عَنْ شِمَالِهِ فَلاَ يَرَى إِلاَّ النَّارَ، فَلْيَتَّقِيَنَّ أَحَدُكُمُ النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ، فَإِنْ لَمْ يَجِدْ فَبِكَلِمَةٍ طَيِّبَةٍ ‏"‏‏.‏  
- **Sumber halaman:** sahih-bukhari-24-zakat.md, p.1

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Seven shaded, Hadith 1423)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Book 24, siapakah tujuh golongan yang mendapat naungan Allah pada hari tiada naungan melainkan naungan-Nya? Sertakan rujukan.

**Agent Response:**

Berdasarkan **Sahih al-Bukhari Book 24 (Obligatory Charity Tax/Zakat)**, tujuh golongan yang mendapat naungan Allah pada hari tiada naungan selain naungan-Nya adalah:

1. Pemimpin yang adil - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
2. Pemuda yang tumbuh dalam ibadah kepada Allah - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
3. Orang yang hatinya selalu terpaut dengan masjid - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
4. Dua orang yang saling mencintai hanya karena Allah; mereka berkumpul dan berpisah dalam sebab Allah - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
5. Orang yang diajak oleh seorang wanita berkedudukan dan cantik untuk perbuatan zina, lalu ia menolak dengan mengatakan, “Sesungguhnya aku takut kepada Allah” - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
6. Orang yang bersedekah secara rahasia sehingga tangan kirinya tidak mengetahui apa yang diberikan oleh tangan kanannya - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  
7. Orang yang mengingat Allah dalam kesendirian sehingga kedua matanya bercucuran air mata - Sahih al-Bukhari 1423; sahih-bukhari-24-zakat.md, p.1  

**Nabi ﷺ bersabda dalam teks Arab:**

حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي خُبَيْبُ بْنُ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ سَبْعَةٌ يُظِلُّهُمُ اللَّهُ تَعَالَى فِي ظِلِّهِ يَوْمَ لاَ ظِلَّ إِلاَّ ظِلُّهُ إِمَامٌ عَدْلٌ، وَشَابٌّ نَشَأَ فِي عِبَادَةِ اللَّهِ، وَرَجُلٌ قَلْبُهُ مُعَلَّقٌ فِي الْمَسَاجِدِ، وَرَجُلاَنِ تَحَابَّا فِي اللَّهِ اجْتَمَعَا عَلَيْهِ وَتَفَرَّقَا عَلَيْهِ، وَرَجُلٌ دَعَتْهُ امْرَأَةٌ ذَاتُ مَنْصِبٍ وَجَمَالٍ فَقَالَ إِنِّي أَخَافُ اللَّهَ، وَرَجُلٌ تَصَدَّقَ بِصَدَقَةٍ فَأَخْفَاهَا حَتَّى لاَ تَعْلَمَ شِمَالُهُ مَا تُنْفِقُ يَمِينُهُ، وَرَجُلٌ ذَكَرَ اللَّهَ خَالِيًا فَفَاضَتْ عَيْنَاهُ ‏"‏‏.‏

**English translation:**

Narrated Abu Huraira:The Prophet (ﷺ) said, "Seven people will be shaded by Allah under His shade on the day when there will be no shade except His. They are: [1] a just ruler; [2] a young man who has been brought up in the worship of Allah, (i.e. worship Allah (Alone) sincerely from his childhood), [3] a man whose heart is attached to the mosque (who offers the five compulsory congregational prayers in the mosque); [4] two persons who love each other only for Allah's sake and they meet and part in Allah's cause only; [5] a man who refuses the call of a charming woman of noble birth for an illegal sexual intercourse with her and says: I am afraid of Allah; [6] a person who practices charity so secretly that his left hand does not know what his right hand has given (i.e. nobody knows how much he has given in charity). [7] a person who remembers Allah in seclusion and his eyes get flooded with tears

**Rujukan:**  
- **Narrator:** Abu Huraira  
- **Hadith number:** Sahih al-Bukhari 1423  
- **In-book reference:** Book 24, Hadith 27  
- **Source page:** sahih-bukhari-24-zakat.md, p.1  
- **URL:** https://sunnah.com/bukhari:1423

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 25: Hajj / Pilgrimage)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj / Pilgrimage), what did Umar bin Al-Khattab say when he kissed the Black Stone (Hajar al-Aswad)?

**Agent Response:**

I don’t have that in the knowledge base.

</details>
