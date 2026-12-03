# QA Report: Sahih al-Bukhari, Book 15 (Invoking Allah for Rain / Kitab al-Istisqa)

- **KB ID:** `sahih-bukhari-15-istisqa` (`v1.0.0`)
- **Date Tested:** 2026-12-03 / 2026-12-04
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-15 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `35 / 35` chunks (`34 / 34` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Turning cloak inside out) | In Sahih al-Bukhari Book 15 (Invoking Allah for Rain / Kitab al-Istisqa), how did the Prophet turn his cloak inside out when praying for rain? Include Arabic and citation. | Sahih al-Bukhari 1005 / 1011 / 1027 | ✅ | ✅ | Retrieved 1027, 1011, and 1005 explaining right side placed over left side with verbatim Arabic and URLs |
| 2 | Umar & Al-'Abbas praying for rain | In Sahih al-Bukhari Book 15 (Istisqa), what did Umar bin Al-Khattab do with Al-Abbas bin Abdul Muttalib whenever drought threatened them? | Sahih al-Bukhari 1010 (`Anas`) | ✅ | ✅ | Retrieved 1010 with exact narration and citation |
| 3 | Bedouin asking for rain on Friday | In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet do when a man entered the mosque on Friday complaining that livestock were destroyed and roads were cut off? | Sahih al-Bukhari 1013 / 1014 / 1016 (`Anas`) | ✅ | ✅ | Retrieved Friday Istisqa' narrations with exact details and citations |
| 4 | Raising hands during Istisqa' | In Sahih al-Bukhari Book 15 (Istisqa), how high did the Prophet raise his hands when invoking Allah for rain according to Anas bin Malik? | Sahih al-Bukhari 1030 / 1031 (`Anas`) | ✅ | ✅ | Retrieved 1030 and 1031 confirming whiteness of armpits visible |
| 5 | Dua when seeing rain | In Sahih al-Bukhari Book 15 (Istisqa), what dua did the Prophet say whenever he saw rain according to Aisha? Include Arabic and citation. | Sahih al-Bukhari 1032 (`Aisha`) | ✅ | ✅ | Retrieved 1032 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 6 | Reaction to strong wind | In Sahih al-Bukhari Book 15 (Istisqa), how did the Prophet react whenever a strong wind blew according to Anas? | Sahih al-Bukhari 1034 (`Anas`) | ✅ | ✅ | Retrieved 1034 with exact narration and citation |
| 7 | Victory with As-Saba wind | In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet say about being granted victory with As-Saba wind and how the nation of Ad was destroyed? | Sahih al-Bukhari 1035 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1035 with exact wording and citation |
| 8 | Bless our Sham and our Yemen | In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet say when he prayed for Allah to bless Sham and Yemen and people asked about Najd? | Sahih al-Bukhari 1037 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved 1037 with verbatim Arabic, English, narrator, and citation |
| 9 | Cross-lingual Malay + End boundary (Five Keys of the Unseen) | Dalam Sahih al-Bukhari Kitab al-Istisqa (Book 15), apakah lima kunci ilmu ghaib yang hanya diketahui oleh Allah menurut hadis Ibn Umar? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1039 (`Ibn 'Umar`) | ✅ | ✅ | Answered accurately in Malay with all 5 keys, verbatim Arabic, and Sunnah.com URL |
| 10 | Out-of-scope grounding (Book 16: Eclipses) | In Sahih al-Bukhari Book 16 (Eclipses / Kitab al-Kusuf), what did the Prophet say about the sun and the moon being two signs of Allah that do not eclipse for anyone's death or life? | Out of scope (Book 16 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Turning cloak inside out, Hadiths 1005 / 1011 / 1027)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Invoking Allah for Rain / Kitab al-Istisqa), how did the Prophet turn his cloak inside out when praying for rain? Include Arabic and citation.

**Agent Response:**

According to the retrieved passages from **Sahih al-Bukhari, Book 15 - Invoking Allah for Rain (Istisqaa)**, the Prophet ﷺ **turned his cloak inside out** during the rain-prayer. The most explicit description of the manner is given in **Sahih al-Bukhari 1027**, where the turning of the cloak is explained as putting **the right side of the cloak on the left side**.

## Direct answer: how the cloak was turned

### Sahih al-Bukhari 1027  
**Narrator:** Narrated `Abbad bin Tamim from his uncle; the added explanation is from Abu Bakr  
**English translation:**  
Narrated `Abbad bin Tamim from his uncle who said: "The Prophet (ﷺ) went out to the Musalla to offer the Istisqa' prayer, faced the Qibla and offered a two rak`at prayer and turned his cloak inside out." Narrated Abu Bakr, "The Prophet (ﷺ) put the right side of his cloak on his left side"

**Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، قَالَ حَدَّثَنَا سُفْيَانُ، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي بَكْرٍ، سَمِعَ عَبَّادَ بْنَ تَمِيمٍ، عَنْ عَمِّهِ، قَالَ خَرَجَ النَّبِيُّ صلى الله عليه وسلم إِلَى الْمُصَلَّى يَسْتَسْقِي، وَاسْتَقْبَلَ الْقِبْلَةَ فَصَلَّى رَكْعَتَيْنِ، وَقَلَبَ رِدَاءَهُ‏.‏ قَالَ سُفْيَانُ فَأَخْبَرَنِي الْمَسْعُودِيُّ عَنْ أَبِي بَكْرٍ قَالَ جَعَلَ الْيَمِينَ عَلَى الشِّمَالِ‏.‏

**Reference:** Sahih al-Bukhari 1027 | In-book reference: Book 15, Hadith 22 | https://sunnah.com/bukhari:1027 | sahih-bukhari-15-istisqa.md, p.1

So, based on this passage, the Prophet ﷺ turned his cloak inside out by **placing the right side of it over the left side**:  
**جَعَلَ الْيَمِينَ عَلَى الشِّمَالِ**  
Reference: Sahih al-Bukhari 1027 | In-book reference: Book 15, Hadith 22 | https://sunnah.com/bukhari:1027 | sahih-bukhari-15-istisqa.md, p.1

---

## Supporting passages that state he turned his cloak inside out

### Sahih al-Bukhari 1011  
**Narrator:** Narrated `Abdullah bin Zaid  
**English translation:**  
Narrated `Abdullah bin Zaid: The Prophet (ﷺ) turned his cloak inside out on Istisqa

**Arabic text:**  
حَدَّثَنَا إِسْحَاقُ، قَالَ حَدَّثَنَا وَهْبٌ، قَالَ أَخْبَرَنَا شُعْبَةُ، عَنْ مُحَمَّدِ بْنِ أَبِي بَكْرٍ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَبْدِ اللَّهِ بْنِ زَيْدٍ، أَنَّ النَّبِيَّ صلى الله عليه وسلم اسْتَسْقَى فَقَلَبَ رِدَاءَهُ‏.‏

**Reference:** Sahih al-Bukhari 1011 | In-book reference: Book 15, Hadith 6 | https://sunnah.com/bukhari:1011 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1005  
**Narrator:** Narrated `Abbad bin Tamim's uncle  
**English translation:**  
Narrated `Abbad bin Tamim's uncle: The Prophet (ﷺ) went out to offer the Istisqa' prayer and turned (and put on) his cloak inside out

**Arabic text:**  
حَدَّثَنَا أَبُو نُعَيْمٍ، قَالَ حَدَّثَنَا سُفْيَانُ، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي بَكْرٍ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَمِّهِ، قَالَ خَرَجَ النَّبِيُّ صلى الله عليه وسلم يَسْتَسْقِي وَحَوَّلَ رِدَاءَهُ‏.‏

**Reference:** Sahih al-Bukhari 1005 | In-book reference: Book 15, Hadith 1 | https://sunnah.com/bukhari:1005 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1026  
**Narrator:** Narrated `Abbad bin Tamim from his uncle  
**English translation:**  
Narrated `Abbad bin Tamim from his uncle who said: "The Prophet (ﷺ) invoked Allah for rain and offered a two rak`at prayer and he put his cloak inside out

**Arabic text:**  
حَدَّثَنَا قُتَيْبَةُ بْنُ سَعِيدٍ، قَالَ حَدَّثَنَا سُفْيَانُ، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي بَكْرٍ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَمِّهِ، أَنَّ النَّبِيَّ صلى الله عليه وسلم اسْتَسْقَى فَصَلَّى رَكْعَتَيْنِ، وَقَلَبَ رِدَاءَهُ‏.‏

**Reference:** Sahih al-Bukhari 1026 | In-book reference: Book 15, Hadith 21 | https://sunnah.com/bukhari:1026 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1024  
**Narrator:** Narrated `Abbad bin Tamim  
**English translation:**  
Narrated `Abbad bin Tamim: from his uncle who said, "The Prophet (ﷺ) went out to invoke Allah for rain. He faced the Qibla invoking Allah. He turned over his cloak (inside out) and then offered two rak`at and recited the Qur'an aloud in them

**Arabic text:**  
حَدَّثَنَا أَبُو نُعَيْمٍ، حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَمِّهِ، قَالَ خَرَجَ النَّبِيُّ صلى الله عليه وسلم يَسْتَسْقِي فَتَوَجَّهَ إِلَى الْقِبْلَةِ يَدْعُو، وَحَوَّلَ رِدَاءَهُ، ثُمَّ صَلَّى رَكْعَتَيْنِ جَهَرَ فِيهِمَا بِالْقِرَاءَةِ‏.‏

**Reference:** Sahih al-Bukhari 1024 | In-book reference: Book 15, Hadith 19 | https://sunnah.com/bukhari:1024 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1028  
**Narrator:** Narrated `Abdullah bin Zaid Al-Ansari  
**English translation:**  
Narrated `Abdullah bin Zaid Al-Ansari: The Prophet (ﷺ) went out towards the Musalla in order to offer the Istisqa' prayer and when he intended to invoke (Allah) or started invoking, he faced the Qibla and turned his cloak inside out

**Arabic text:**  
حَدَّثَنَا مُحَمَّدٌ، قَالَ أَخْبَرَنَا عَبْدُ الْوَهَّابِ، قَالَ حَدَّثَنَا يَحْيَى بْنُ سَعِيدٍ، قَالَ أَخْبَرَنِي أَبُو بَكْرِ بْنُ مُحَمَّدٍ، أَنَّ عَبَّادَ بْنَ تَمِيمٍ، أَخْبَرَهُ أَنَّ عَبْدَ اللَّهِ بْنَ زَيْدٍ الأَنْصَارِيَّ أَخْبَرَهُ أَنَّ النَّبِيَّ صلى الله عليه وسلم خَرَجَ إِلَى الْمُصَلَّى يُصَلِّي، وَأَنَّهُ لَمَّا دَعَا ـ أَوْ أَرَادَ أَنْ يَدْعُوَ ـ اسْتَقْبَلَ الْقِبْلَةَ وَحَوَّلَ رِدَاءَهُ‏.‏ قَالَ أَبُو عَبْدِ اللَّهِ ابْنُ زَيْدٍ هَذَا مَازِنِيٌّ، وَالأَوَّلُ كُوفِيٌّ هُوَ ابْنُ يَزِيدَ‏.‏

**Reference:** Sahih al-Bukhari 1028 | In-book reference: Book 15, Hadith 23 | https://sunnah.com/bukhari:1028 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1023  
**Narrator:** Narrated `Abbad bin Tamim  
**English translation:**  
Narrated `Abbad bin Tamim: that his uncle (who was one of the companions of the Prophet) had told him, "The Prophet (ﷺ) went out with the people to invoke Allah for rain for them. He stood up and invoked Allah for rain, then faced the Qibla and turned his cloak (inside out) and it rained

**Arabic text:**  
حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ حَدَّثَنِي عَبَّادُ بْنُ تَمِيمٍ، أَنَّ عَمَّهُ ـ وَكَانَ مِنْ أَصْحَابِ النَّبِيِّ صلى الله عليه وسلم أَخْبَرَهُ أَنَّ النَّبِيَّ صلى الله عليه وسلم خَرَجَ بِالنَّاسِ يَسْتَسْقِي لَهُمْ، فَقَامَ فَدَعَا اللَّهَ قَائِمًا، ثُمَّ تَوَجَّهَ قِبَلَ الْقِبْلَةِ، وَحَوَّلَ رِدَاءَهُ فَأُسْقُوا‏.‏

**Reference:** Sahih al-Bukhari 1023 | In-book reference: Book 15, Hadith 18 | https://sunnah.com/bukhari:1023 | sahih-bukhari-15-istisqa.md, p.1

---

### Sahih al-Bukhari 1025  
**Narrator:** Narrated `Abbad bin Tamim from his uncle  
**English translation:**  
Narrated `Abbad bin Tamim from his uncle: "I saw the Prophet (ﷺ) on the day when he went out to offer the Istisqa' prayer. He turned his back towards the people and faced the Qibla and asked Allah for rain. Then he turned his cloak inside out and led us in a two rak`at prayer and recited the Qur'an aloud in them

**Arabic text:**  
حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، عَنِ الزُّهْرِيِّ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَمِّهِ، قَالَ رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يَوْمَ خَرَجَ يَسْتَسْقِي قَالَ فَحَوَّلَ إِلَى النَّاسِ ظَهْرَهُ، وَاسْتَقْبَلَ الْقِبْلَةَ يَدْعُو، ثُمَّ حَوَّلَ رِدَاءَهُ، ثُمَّ صَلَّى لَنَا رَكْعَتَيْنِ جَهَرَ فِيهِمَا بِالْقِرَاءَةِ‏.‏

**Reference:** Sahih al-Bukhari 1025 | In-book reference: Book 15, Hadith 20 | https://sunnah.com/bukhari:1025 | sahih-bukhari-15-istisqa.md, p.1

</details>

<details>
<summary><strong>Test 2: Umar asking Al-'Abbas to pray for rain (Hadith 1010)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), what did Umar bin Al-Khattab do with Al-Abbas bin Abdul Muttalib whenever drought threatened them?

**Agent Response:**

According to **Sahih al-Bukhari 1010**, in **Book 15 – Invoking Allah for Rain (Istisqaa)**, **Narrated Anas** that whenever drought threatened them, **`Umar bin Al-Khattab used to ask Al-Abbas bin `Abdul Muttalib to invoke Allah for rain**, and he said:

> “O Allah! We used to ask our Prophet to invoke You for rain, and You would bless us with rain, and now we ask his uncle to invoke You for rain. O Allah! Bless us with rain.”  
> - **Sahih al-Bukhari 1010**, In-book reference: **Book 15, Hadith 5**, page **1**, https://sunnah.com/bukhari:1010

The exact Arabic text from the retrieved knowledge base is:

> حَدَّثَنَا الْحَسَنُ بْنُ مُحَمَّدٍ، قَالَ حَدَّثَنَا مُحَمَّدُ بْنُ عَبْدِ اللَّهِ الأَنْصَارِيُّ، قَالَ حَدَّثَنِي أَبِي عَبْدُ اللَّهِ بْنُ الْمُثَنَّى، عَنْ ثُمَامَةَ بْنِ عَبْدِ اللَّهِ بْنِ أَنَسٍ، عَنْ أَنَسٍ، أَنَّ عُمَرَ بْنَ الْخَطَّابِ ـ رضى الله عنه ـ كَانَ إِذَا قَحَطُوا اسْتَسْقَى بِالْعَبَّاسِ بْنِ عَبْدِ الْمُطَّلِبِ فَقَالَ اللَّهُمَّ إِنَّا كُنَّا نَتَوَسَّلُ إِلَيْكَ بِنَبِيِّنَا فَتَسْقِينَا وَإِنَّا نَتَوَسَّلُ إِلَيْكَ بِعَمِّ نَبِيِّنَا فَاسْقِنَا. قَالَ فَيُسْقَوْنَ.  
> - retrieved passage **(1)**, **sahih-bukhari-15-istisqa.md, p.1**

</details>

<details>
<summary><strong>Test 3: Bedouin asking for rain on Friday (Hadiths 1013 / 1014 / 1016)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet do when a man entered the mosque on Friday complaining that livestock were destroyed and roads were cut off?

**Agent Response:**

In the retrieved Sahih al-Bukhari Book 15 (Istisqaa) passages, the Prophet (ﷺ) **invoked Allah for rain** when a man came complaining that **livestock were destroyed and roads were cut off**. The explicit Friday/mosque-related narration in Book 15 says he **raised both hands in supplication**, the people raised their hands with him, and rain began before they left the mosque.

**Important note from the retrieved passages:** the exact wording “livestock destroyed and roads cut off” appears in **1016, 1017, and 1019**, but those passages do **not explicitly mention entering the mosque**. The explicit mosque/Friday wording appears in **1029**, but its complaint is “the livestock, the offspring, and the people have perished,” not “roads were cut off.”

---

### 1. Sahih al-Bukhari 1016 - exact complaint: livestock destroyed and roads cut off; the Prophet invoked Allah for rain

**Narrator:** Narrated Anas  
**Reference:** Sahih al-Bukhari 1016 | In-book reference: Book 15, Hadith 11 | https://sunnah.com/bukhari:1016 | (sahih-bukhari-15-istisqa.md, p.1)

**English translation:**

> Narrated Anas: A man came to the Prophet (ﷺ) and said, "Livestock are destroyed and the roads are cut off." So Allah's Messenger (ﷺ) invoked Allah for rain and it rained from that Friday till the next Friday. The same person came again and said, "Houses have collapsed, roads are cut off, and the livestock are destroyed. Please pray to Allah to withhold the rain." Allah's Messenger (ﷺ) (stood up and) said, "O Allah! (Let it rain) on the plateaus, on the hills, in the valleys and over the places where trees grow." So the clouds cleared away from Medina as clothes are taken off

**Arabic text:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنْ شَرِيكِ بْنِ عَبْدِ اللَّهِ، عَنْ أَنَسٍ، قَالَ جَاءَ رَجُلٌ إِلَى النَّبِيِّ صلى الله عليه وسلم فَقَالَ هَلَكَتِ الْمَوَاشِي وَتَقَطَّعَتِ السُّبُلُ. فَدَعَا، فَمُطِرْنَا مِنَ الْجُمُعَةِ إِلَى الْجُمُعَةِ، ثُمَّ جَاءَ فَقَالَ تَهَدَّمَتِ الْبُيُوتُ وَتَقَطَّعَتِ السُّبُلُ، وَهَلَكَتِ الْمَوَاشِي فَادْعُ اللَّهَ يُمْسِكْهَا. فَقَامَ صلى الله عليه وسلم فَقَالَ   "   اللَّهُمَّ عَلَى الآكَامِ وَالظِّرَابِ وَالأَوْدِيَةِ وَمَنَابِتِ الشَّجَرِ   "   . فَانْجَابَتْ عَنِ الْمَدِينَةِ انْجِيَابَ الثَّوْبِ.

---

### 2. Sahih al-Bukhari 1017 - same complaint; the Prophet prayed/invoked Allah for rain

**Narrator:** Narrated Anas bin Malik  
**Reference:** Sahih al-Bukhari 1017 | In-book reference: Book 15, Hadith 12 | https://sunnah.com/bukhari:1017 | (sahih-bukhari-15-istisqa.md, p.1)

**English translation:**

> Narrated Anas bin Malik: A man came to Allah's Messenger (ﷺ) and said, "O Allah's Messenger (ﷺ)! Livestock are destroyed and the roads are cut off. So please invoke Allah." So Allah's Messenger (ﷺ) prayed and it rained from that Friday to the next Friday. Then he came to Allah's Messenger (ﷺ) and said, "O Allah's Messenger (ﷺ)! Houses have collapsed, roads are cut off and the livestock are destroyed." So Allah's Messenger (ﷺ) prayed, "O Allah! (Let it rain) on the tops of mountains, on the plateaus, in the valleys and over the places where trees grow." So the clouds cleared away from Medina as clothes are taken off

**Arabic text:**

> حَدَّثَنَا إِسْمَاعِيلُ، قَالَ حَدَّثَنِي مَالِكٌ، عَنْ شَرِيكِ بْنِ عَبْدِ اللَّهِ بْنِ أَبِي نَمِرٍ، عَنْ أَنَسِ بْنِ مَالِكٍ، قَالَ جَاءَ رَجُلٌ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ، هَلَكَتِ الْمَوَاشِي وَانْقَطَعَتِ السُّبُلُ، فَادْعُ اللَّهَ، فَدَعَا رَسُولُ اللَّهِ صلى الله عليه وسلم فَمُطِرُوا مِنْ جُمُعَةٍ إِلَى جُمُعَةٍ، فَجَاءَ رَجُلٌ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ، تَهَدَّمَتِ الْبُيُوتُ وَتَقَطَّعَتِ السُّبُلُ وَهَلَكَتِ الْمَوَاشِي. فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم   "   اللَّهُمَّ عَلَى رُءُوسِ الْجِبَالِ وَالآكَامِ وَبُطُونِ الأَوْدِيَةِ وَمَنَابِتِ الشَّجَرِ   "   . فَانْجَابَتْ عَنِ الْمَدِينَةِ انْجِيَابَ الثَّوْبِ.

---

### 3. Sahih al-Bukhari 1019 - same complaint; the Prophet prayed for rain

**Narrator:** Narrated Anas bin Malik  
**Reference:** Sahih al-Bukhari 1019 | In-book reference: Book 15, Hadith 14 | https://sunnah.com/bukhari:1019 | (sahih-bukhari-15-istisqa.md, p.1)

**English translation:**

> Narrated Anas bin Malik: A man came to Allah's Messenger (ﷺ) and said, "O Allah's Messenger (ﷺ)! Livestock are destroyed and the roads are cut off; so please invoke Allah." So Allah's Messenger (ﷺ) prayed for rain and it rained from that Friday till the next Friday. Then a man came to the Prophet (ﷺ) and said, "O Allah's Messenger (ﷺ)! The houses have collapsed, roads are cut off and the livestock are destroyed." So Allah's Messenger (ﷺ) said, "O Allah ! (Let it rain) on the tops of the mountains, on the plateaus, in the valleys and over the places where trees grow." So the clouds cleared away from Medina as clothes are taken off

**Arabic text:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ شَرِيكِ بْنِ عَبْدِ اللَّهِ بْنِ أَبِي نَمِرٍ، عَنْ أَنَسِ بْنِ مَالِكٍ، أَنَّهُ قَالَ جَاءَ رَجُلٌ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ هَلَكَتِ الْمَوَاشِي، وَتَقَطَّعَتِ السُّبُلُ، فَادْعُ اللَّهَ. فَدَعَا اللَّهَ، فَمُطِرْنَا مِنَ الْجُمُعَةِ إِلَى الْجُمُعَةِ، فَجَاءَ رَجُلٌ إِلَى النَّبِيِّ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ، تَهَدَّمَتِ الْبُيُوتُ وَتَقَطَّعَتِ السُّبُلُ وَهَلَكَتِ الْمَوَاشِي. فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم   "   اللَّهُمَّ عَلَى ظُهُورِ الْجِبَالِ وَالآكَامِ وَبُطُونِ الأَوْدِيَةِ وَمَنَابِتِ الشَّجَرِ   "   . فَانْجَابَتْ عَنِ الْمَدِينَةِ انْجِيَابَ الثَّوْبِ.

---

### 4. Sahih al-Bukhari 1029 - explicit Friday/mosque narration; the Prophet raised both hands, and rain began before they left the mosque

**Narrator:** Narrated Anas bin Malik  
**Reference:** Sahih al-Bukhari 1029 | In-book reference: Book 15, Hadith 24 | https://sunnah.com/bukhari:1029 | (sahih-bukhari-15-istisqa.md, p.1)

**English translation:**

> Narrated Anas bin Malik: A bedouin came to Allah's Messenger (ﷺ) on a Friday and said, "O Allah's Messenger ! The livestock, the offspring, and the people have perished." So, Allah's Messenger (ﷺ) raised both his hands invoking Allah (for rain) and the people too raised their hands with Allah's Messenger (ﷺ) invoking Allah (for rain). We had not left the mosque when it started raining. It rained till the next Friday when the same man came to Allah's Messenger (ﷺ) and said, "O Allah's Messenger! The travelers are compelled to postpone their journeys (because of excessive rain) and the roads are overflowed

**Arabic text:**

> قَالَ أَيُّوبُ بْنُ سُلَيْمَانَ حَدَّثَنِي أَبُو بَكْرِ بْنُ أَبِي أُوَيْسٍ، عَنْ سُلَيْمَانَ بْنِ بِلاَلٍ، قَالَ يَحْيَى بْنُ سَعِيدٍ سَمِعْتُ أَنَسَ بْنَ مَالِكٍ، قَالَ أَتَى رَجُلٌ أَعْرَابِيٌّ مِنْ أَهْلِ الْبَدْوِ إِلَى رَسُولِ اللَّهِ صلى الله عليه وسلم يَوْمَ الْجُمُعَةِ فَقَالَ يَا رَسُولَ اللَّهِ، هَلَكَتِ الْمَاشِيَةُ هَلَكَ الْعِيَالُ هَلَكَ النَّاسُ. فَرَفَعَ رَسُولُ اللَّهِ صلى الله عليه وسلم يَدَيْهِ يَدْعُو، وَرَفَعَ النَّاسُ أَيْدِيَهُمْ مَعَهُ يَدْعُونَ، قَالَ فَمَا خَرَجْنَا مِنَ الْمَسْجِدِ حَتَّى مُطِرْنَا، فَمَا زِلْنَا نُمْطَرُ حَتَّى كَانَتِ الْجُمُعَةُ الأُخْرَى، فَأَتَى الرَّجُلُ إِلَى نَبِيِّ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ، بَشِقَ الْمُسَافِرُ، وَمُنِعَ الطَّرِيقُ.

</details>

<details>
<summary><strong>Test 4: Raising hands during Istisqa' (Hadiths 1030 / 1031)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), how high did the Prophet raise his hands when invoking Allah for rain according to Anas bin Malik?

**Agent Response:**

According to Anas bin Malik in Sahih al-Bukhari Book 15 (Istisqa), the Prophet ﷺ raised his hands so high during the rain invocation that the whiteness of his armpits became visible.

**Sahih al-Bukhari 1031**  
**Narrator:** Anas bin Malik  
**Reference:** Sahih al-Bukhari 1031 | In-book reference: Book 15, Hadith 26 | https://sunnah.com/bukhari:1031  
**Arabic text:**  
حَدَّثَنَا مُحَمَّدُ بْنُ بَشَّارٍ، حَدَّثَنَا يَحْيَى، وَابْنُ أَبِي عَدِيٍّ، عَنْ سَعِيدٍ، عَنْ قَتَادَةَ، عَنْ أَنَسِ بْنِ مَالِكٍ، قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم لاَ يَرْفَعُ يَدَيْهِ فِي شَىْءٍ مِنْ دُعَائِهِ إِلاَّ فِي الاِسْتِسْقَاءِ، وَإِنَّهُ يَرْفَعُ حَتَّى يُرَى بَيَاضُ إِبْطَيْهِ‏.‏  

**English translation:**  
Narrated Anas bin Malik: The Prophet (ﷺ) never raised his hands for any invocation except for that of Istisqa' and he used to raise them so much that the whiteness of his armpits became visible.  

**Source/page:** (sahih-bukhari-15-istisqa.md, p.1)

**Sahih al-Bukhari 1030**  
**Narrator:** Anas (as added in the chain)  
**Reference:** Sahih al-Bukhari 1030 | In-book reference: Book 15, Hadith 25 | https://sunnah.com/bukhari:1030  
**Arabic text:**  
وَقَالَ الأُوَيْسِيُّ حَدَّثَنِي مُحَمَّدُ بْنُ جَعْفَرٍ، عَنْ يَحْيَى بْنِ سَعِيدٍ، وَشَرِيكٍ، سَمِعَا أَنَسًا، عَنِ النَّبِيِّ صلى الله عليه وسلم أَنَّهُ رَفَعَ يَدَيْهِ حَتَّى رَأَيْتُ بَيَاضَ إِبْطَيْهِ‏.‏  

**English translation:**  
The narrator Anas added that the Prophet (ﷺ) raised his hands (during the invocation) to such an extent that the whiteness of his armpits was visible  

**Source/page:** (sahih-bukhari-15-istisqa.md, p.1)

</details>

<details>
<summary><strong>Test 5: Dua when seeing rain (Hadith 1032)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), what dua did the Prophet say whenever he saw rain according to Aisha? Include Arabic and citation.

**Agent Response:**

According to the retrieved passage from **Sahih al-Bukhari Book 15 (Istisqa)**:

**Narrator:** Narrated Aisha  
**Hadith number:** Sahih al-Bukhari 1032 - Book 15, Hadith 27  
**English translation:**  
> Narrated Aisha: Whenever Allah's Messenger (ﷺ) saw the rain, he used to say, "O Allah! Let it be a strong fruitful rain"

**Exact Arabic text:**  
> حَدَّثَنَا مُحَمَّدٌ ـ هُوَ ابْنُ مُقَاتِلٍ أَبُو الْحَسَنِ الْمَرْوَزِيُّ ـ قَالَ أَخْبَرَنَا عَبْدُ اللَّهِ، قَالَ أَخْبَرَنَا عُبَيْدُ اللَّهِ، عَنْ نَافِعٍ، عَنِ الْقَاسِمِ بْنِ مُحَمَّدٍ، عَنْ عَائِشَةَ، أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ إِذَا رَأَى الْمَطَرَ قَالَ ‏ "‏ صَيِّبًا نَافِعًا ‏"‏‏.‏ تَابَعَهُ الْقَاسِمُ بْنُ يَحْيَى عَنْ عُبَيْدِ اللَّهِ‏.‏ وَرَوَاهُ الأَوْزَاعِيُّ وَعُقَيْلٌ عَنْ نَافِعٍ‏.‏

The dua itself is:  
> **صَيِّبًا نَافِعًا**

**Reference:** Sahih al-Bukhari 1032 | In-book reference: Book 15, Hadith 27 | https://sunnah.com/bukhari:1032 | source file: sahih-bukhari-15-istisqa.md, p.1

</details>

<details>
<summary><strong>Test 6: Reaction to strong wind (Hadith 1034)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), how did the Prophet react whenever a strong wind blew according to Anas?

**Agent Response:**

According to **Sahih al-Bukhari 1034**, **Book 15 - Invoking Allah for Rain (Istisqaa)**, **Hadith 29**, narrated by **Anas**:

**Arabic text:**  
> حَدَّثَنَا سَعِيدُ بْنُ أَبِي مَرْيَمَ، قَالَ أَخْبَرَنَا مُحَمَّدُ بْنُ جَعْفَرٍ، قَالَ أَخْبَرَنِي حُمَيْدٌ، أَنَّهُ سَمِعَ أَنَسًا، يَقُولُ كَانَتِ الرِّيحُ الشَّدِيدَةُ إِذَا هَبَّتْ عُرِفَ ذَلِكَ فِي وَجْهِ النَّبِيِّ صلى الله عليه وسلم‏.‏

**English translation:**  
> Narrated Anas: Whenever a strong wind blew, anxiety appeared on the face of the Prophet (fearing that wind might be a sign of Allah's wrath)

**Reference:**  
Sahih al-Bukhari 1034 | In-book reference: Book 15, Hadith 29 | https://sunnah.com/bukhari:1034  
Source file/page: `sahih-bukhari-15-istisqa.md`, p.1

</details>

<details>
<summary><strong>Test 7: Victory with As-Saba wind (Hadith 1035)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet say about being granted victory with As-Saba wind and how the nation of Ad was destroyed?

**Agent Response:**

In **Sahih al-Bukhari, Book 15 (Invoking Allah for Rain / Istisqaa)**, the Prophet (ﷺ) said that he was granted victory with **As-Saba**, and the nation of **‘Ad** was destroyed by **Ad-Dabur (westerly wind)**.

**Hadith number:** Sahih al-Bukhari 1035  
**Book:** 15 - Invoking Allah for Rain (Istisqaa) (كتاب الاستسقاء)  
**Narrator:** Narrated Ibn `Abbas  
**In-book reference:** Book 15, Hadith 30  
**Source:** https://sunnah.com/bukhari:1035  
**File/page:** sahih-bukhari-15-istisqa.md, p.1  

**English translation:**  
Narrated Ibn `Abbas: The Prophet (ﷺ) said,  
> "I was granted victory with As-Saba and the nation of 'Ad was destroyed by Ad- Dabur (westerly wind)"  
Source: Sahih al-Bukhari 1035, sahih-bukhari-15-istisqa.md, p.1

**Exact Arabic text:**  
> حَدَّثَنَا مُسْلِمٌ، قَالَ حَدَّثَنَا شُعْبَةُ، عَنِ الْحَكَمِ، عَنْ مُجَاهِدٍ، عَنِ ابْنِ عَبَّاسٍ، أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏ "‏ نُصِرْتُ بِالصَّبَا، وَأُهْلِكَتْ عَادٌ بِالدَّبُورِ ‏"‏‏.‏  
Source: Sahih al-Bukhari 1035, sahih-bukhari-15-istisqa.md, p.1

</details>

<details>
<summary><strong>Test 8: Bless our Sham and our Yemen (Hadith 1037)</strong></summary>

**Query:** In Sahih al-Bukhari Book 15 (Istisqa), what did the Prophet say when he prayed for Allah to bless Sham and Yemen and people asked about Najd?

**Agent Response:**

In Sahih al-Bukhari Book 15 (Istisqa), when the Prophet ﷺ said, “O Allah! Bless our Sham and our Yemen,” and the people said, “Our Najd as well,” he repeated the supplication for Sham and Yemen. When they again asked about Najd, he said that there would be earthquakes and afflictions, and from there the side of the head of Satan would come out.

**Exact Arabic text:**  
حَدَّثَنَا مُحَمَّدُ بْنُ الْمُثَنَّى، قَالَ حَدَّثَنَا حُسَيْنُ بْنُ الْحَسَنِ، قَالَ حَدَّثَنَا ابْنُ عَوْنٍ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، قَالَ اللَّهُمَّ بَارِكْ لَنَا فِي شَامِنَا وَفِي يَمَنِنَا‏.‏ قَالَ قَالُوا وَفِي نَجْدِنَا قَالَ قَالَ اللَّهُمَّ بَارِكْ لَنَا فِي شَامِنَا وَفِي يَمَنِنَا‏.‏ قَالَ قَالُوا وَفِي نَجْدِنَا قَالَ قَالَ هُنَاكَ الزَّلاَزِلُ وَالْفِتَنُ، وَبِهَا يَطْلُعُ قَرْنُ الشَّيْطَانِ‏.‏  
Source: `sahih-bukhari-15-istisqa.md`, p.1.

**English translation:**  
Narrated Ibn `Umar: (The Prophet) said, “O Allah! Bless our Sham and our Yemen.” People said, “Our Najd as well.” The Prophet again said, “O Allah! Bless our Sham and Yemen.” They said again, “Our Najd as well.” On that the Prophet (ﷺ) said, “There will appear earthquakes and afflictions, and from there will come out the side of the head of Satan.”  
Source: `sahih-bukhari-15-istisqa.md`, p.1.

**Narrator:** Narrated Ibn `Umar  
**Hadith number:** Sahih al-Bukhari 1037  
**In-book reference:** Book 15, Hadith 32  
**Reference:** Sahih al-Bukhari 1037 | https://sunnah.com/bukhari:1037 | `sahih-bukhari-15-istisqa.md`, p.1.

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay + End boundary (Five Keys of the Unseen, Hadith 1039)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Istisqa (Book 15), apakah lima kunci ilmu ghaib yang hanya diketahui oleh Allah menurut hadis Ibn Umar? Sertakan teks Arab dan rujukan.

**Agent Response:**

Menurut hadis Ibn `Umar dalam **Sahih al-Bukhari, Book 15 (Kitab al-Istisqa’), Hadith 1039**, Rasulullah ﷺ bersabda bahwa **lima kunci ilmu gaib** yang hanya diketahui oleh Allah adalah:

1. Tidak ada seorang pun yang mengetahui apa yang akan terjadi besok.  
2. Tidak ada seorang pun yang mengetahui apa yang ada dalam rahim.  
3. Tidak ada seorang pun yang mengetahui apa yang akan ia peroleh besok.  
4. Tidak ada seorang pun yang mengetahui di tempat mana ia akan mati.  
5. Tidak ada seorang pun yang mengetahui kapan hujan akan turun.  

Rujukan: **Sahih al-Bukhari 1039 | In-book reference: Book 15, Hadith 34 | https://sunnah.com/bukhari:1039 | (sahih-bukhari-15-istisqa.md, p.1)**

### Teks Arab
حَدَّثَنَا مُحَمَّدُ بْنُ يُوسُفَ، قَالَ حَدَّثَنَا سُفْيَانُ، عَنْ عَبْدِ اللَّهِ بْنِ دِينَارٍ، عَنِ ابْنِ عُمَرَ، قَالَ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ مِفْتَاحُ الْغَيْبِ خَمْسٌ لاَ يَعْلَمُهَا إِلاَّ اللَّهُ لاَ يَعْلَمُ أَحَدٌ مَا يَكُونُ فِي غَدٍ، وَلاَ يَعْلَمُ أَحَدٌ مَا يَكُونُ فِي الأَرْحَامِ، وَلاَ تَعْلَمُ نَفْسٌ مَاذَا تَكْسِبُ غَدًا، وَمَا تَدْرِي نَفْسٌ بِأَىِّ أَرْضٍ تَمُوتُ، وَمَا يَدْرِي أَحَدٌ مَتَى يَجِيءُ الْمَطَرُ ‏"‏‏.‏

Rujukan: **Sahih al-Bukhari 1039 | In-book reference: Book 15, Hadith 34 | https://sunnah.com/bukhari:1039 | (sahih-bukhari-15-istisqa.md, p.1)**

### Terjemahan Inggris
Narrated Ibn `Umar: Allah's Messenger (ﷺ) said, "Keys of the unseen knowledge are five which nobody knows but Allah . . . nobody knows what will happen tomorrow; nobody knows what is in the womb; nobody knows what he will gain tomorrow; nobody knows at what place he will die; and nobody knows when it will rain"

Rujukan: **Sahih al-Bukhari 1039 | In-book reference: Book 15, Hadith 34 | https://sunnah.com/bukhari:1039 | (sahih-bukhari-15-istisqa.md, p.1)**

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 16: Eclipses)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses / Kitab al-Kusuf), what did the Prophet say about the sun and the moon being two signs of Allah that do not eclipse for anyone's death or life?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages do not contain Sahih al-Bukhari Book 16 (Eclipses / Kitab al-Kusuf) or the requested statement about the sun and moon being two signs of Allah that do not eclipse for anyone’s death or life. The provided passages are from Book 10 (Hadiths 748, 806, 745; sahih-bukhari-10-adhan.md), Book 8 (Hadith 431; sahih-bukhari-08-salat.md), Book 9 (Hadiths 573, 554, 583; sahih-bukhari-09-prayer-times.md), and Book 4 (Hadith 184; sahih-bukhari-04-wudu.md).

</details>
