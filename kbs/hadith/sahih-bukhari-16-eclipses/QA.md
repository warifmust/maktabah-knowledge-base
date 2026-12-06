# QA Report: Sahih al-Bukhari, Book 16 (Eclipses / Kitab al-Kusuf)

- **KB ID:** `sahih-bukhari-16-eclipses` (`v1.0.0`)
- **Date Tested:** 2026-12-06
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-16 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `24 / 24` chunks (`24 / 24` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Dragging cloak to Mosque) | In Sahih al-Bukhari Book 16 (Eclipses), what did Abu Bakra report the Prophet did immediately when the sun eclipsed (dragging his cloak)? Include Arabic and citation. | Sahih al-Bukhari 1040 (`Abu Bakra`) | ✅ | ✅ | Retrieved 1040 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Sun and moon two signs of Allah | In Sahih al-Bukhari Book 16 (Eclipses / Kitab al-Kusuf), what did the Prophet say about the sun and the moon being two signs of Allah that do not eclipse for anyone's death or life? Include Arabic and citation. | Sahih al-Bukhari 1041 / 1042 / 1060 | ✅ | ✅ | Retrieved 1060 and related Book 16 hadiths with verbatim Arabic and citations |
| 3 | Eclipse on the day Ibrahim died | In Sahih al-Bukhari Book 16 (Eclipses), what happened on the day the Prophet's son Ibrahim died when the sun eclipsed? | Sahih al-Bukhari 1043 / 1060 (`Al-Mughira bin Shu'ba`) | ✅ | ✅ | Retrieved 1043 and 1060 with exact details and citations |
| 4 | Four bowings in two rak'at | In Sahih al-Bukhari Book 16 (Eclipses), how many bowings (Ruku) and rakat did the Prophet perform during the eclipse prayer according to Aisha? | Sahih al-Bukhari 1044 / 1046 / 1064 (`Aisha`) | ✅ | ✅ | Retrieved Aisha narrations confirming 4 bowings in 2 rak'at with citations |
| 5 | Announcement for Eclipse Prayer | In Sahih al-Bukhari Book 16 (Eclipses), what announcement was made when the sun eclipsed in the lifetime of the Prophet according to Abdullah bin Amr? | Sahih al-Bukhari 1045 / 1051 (`'Abdullah bin 'Amr`) | ✅ | ✅ | Retrieved 1045 and 1051 confirming As-Salatu Jami'a with citations |
| 6 | Jewess & punishment of the grave | In Sahih al-Bukhari Book 16 (Eclipses), what happened when a Jewess visited Aisha and mentioned the punishment of the grave? | Sahih al-Bukhari 1050 / 1056 (`'Amra bint 'Abdur-Rahman`) | ✅ | ✅ | Retrieved 1050 and 1056 with exact sequence and citations |
| 7 | Freeing slaves during solar eclipse | In Sahih al-Bukhari Book 16 (Eclipses), what did Asma report the Prophet ordered people to do regarding slaves during the solar eclipse? | Sahih al-Bukhari 1054 (`Asma`) | ✅ | ✅ | Retrieved 1054 confirming order to manumit slaves with citation |
| 8 | Cross-lingual Malay query (Abu Musa / Hour) | Dalam Sahih al-Bukhari Kitab al-Kusuf (Book 16), apakah yang dilakukan oleh Nabi ketika berlaku gerhana matahari kerana bimbang ia adalah Hari Kiamat menurut riwayat Abu Musa? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1059 (`Abu Musa`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | End boundary (Reciting aloud in Eclipse Prayer) | In Sahih al-Bukhari Book 16 (Eclipses), did the Prophet recite the Quran aloud during the eclipse prayer according to Aisha (Hadith 1066)? Include Arabic and citation. | Sahih al-Bukhari 1066 (`'Aisha`) | ✅ | ✅ | Retrieved 1066 with verbatim Arabic, English, narrator, and citation |
| 10 | Out-of-scope grounding (Book 17: Sujud al-Tilawah) | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when the Prophet recited Surat An-Najm and prostrated along with Muslims and pagans? | Out of scope (Book 17 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Dragging cloak to Mosque, Hadith 1040)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), what did Abu Bakra report the Prophet did immediately when the sun eclipsed (dragging his cloak)? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 16 (Eclipses), Abu Bakra reported that when the sun eclipsed, the Prophet (ﷺ) **stood up dragging his cloak until he entered the Mosque**, then led them in a two-rak`at prayer until the eclipse cleared.

**Arabic text:**  
حَدَّثَنَا عَمْرُو بْنُ عَوْنٍ، قَالَ حَدَّثَنَا خَالِدٌ، عَنْ يُونُسَ، عَنِ الْحَسَنِ، عَنْ أَبِي بَكْرَةَ، قَالَ كُنَّا عِنْدَ رَسُولِ اللَّهِ صلى الله عليه وسلم فَانْكَسَفَتِ الشَّمْسُ، فَقَامَ النَّبِيُّ صلى الله عليه وسلم يَجُرُّ رِدَاءَهُ حَتَّى دَخَلَ الْمَسْجِدَ، فَدَخَلْنَا فَصَلَّى بِنَا رَكْعَتَيْنِ، حَتَّى انْجَلَتِ الشَّمْسُ فَقَالَ صلى الله عليه وسلم ‏ "‏ إِنَّ الشَّمْسَ وَالْقَمَرَ لاَ يَنْكَسِفَانِ لِمَوْتِ أَحَدٍ، فَإِذَا رَأَيْتُمُوهُمَا فَصَلُّوا، وَادْعُوا، حَتَّى يُكْشَفَ مَا بِكُمْ ‏"‏‏.‏

**English translation:**  
Narrated Abu Bakra: We were with Allah's Messenger (ﷺ) when the sun eclipsed. Allah's Messenger (ﷺ) stood up dragging his cloak till he entered the Mosque. He led us in a two-rak`at prayer till the sun (eclipse) had cleared. Then the Prophet (ﷺ) said, "The sun and the moon do not eclipse because of someone's death. So whenever you see these eclipses pray and invoke (Allah) till the eclipse is over

**Narrator:** Abu Bakra  
**Hadith number:** Sahih al-Bukhari 1040  
**Reference:** Sahih al-Bukhari 1040 | In-book reference: Book 16, Hadith 1 | https://sunnah.com/bukhari:1040  
**Source page:** sahih-bukhari-16-eclipses.md, p.1

</details>

<details>
<summary><strong>Test 2: Sun and moon two signs of Allah (Hadiths 1041 / 1042 / 1060)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses / Kitab al-Kusuf), what did the Prophet say about the sun and the moon being two signs of Allah that do not eclipse for anyone's death or life? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 16 (Eclipses / كتاب الكسوف), the Prophet ﷺ said that the sun and moon are signs of Allah and do not eclipse because of anyone’s death or life.

**Sahih al-Bukhari 1060**  
**Narrator:** Narrated Al-Mughira bin Shu`ba  
**In-book reference:** Book 16, Hadith 19  
**Reference:** Sahih al-Bukhari 1060 | https://sunnah.com/bukhari:1060 | source page: sahih-bukhari-16-eclipses.md, p.1

**Arabic text (exact from retrieved passage):**  
حَدَّثَنَا أَبُو الْوَلِيدِ، قَالَ حَدَّثَنَا زَائِدَةُ، قَالَ حَدَّثَنَا زِيَادُ بْنُ عِلاَقَةَ، قَالَ سَمِعْتُ الْمُغِيرَةَ بْنَ شُعْبَةَ، يَقُولُ انْكَسَفَتِ الشَّمْسُ يَوْمَ مَاتَ إِبْرَاهِيمُ، فَقَالَ النَّاسُ انْكَسَفَتْ لِمَوْتِ إِبْرَاهِيمَ‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ إِنَّ الشَّمْسَ وَالْقَمَرَ آيَتَانِ مِنْ آيَاتِ اللَّهِ، لاَ يَنْكَسِفَانِ لِمَوْتِ أَحَدٍ وَلاَ لِحَيَاتِهِ، فَإِذَا رَأَيْتُمُوهُمَا فَادْعُوا اللَّهَ وَصَلُّوا حَتَّى يَنْجَلِيَ ‏"‏‏.

**English translation (exact from retrieved passage):**  
Narrated Al-Mughira bin Shu`ba: On the day of Ibrahim's death, the sun eclipsed and the people said that the eclipse was due to the death of Ibrahim (the son of the Prophet). Allah's Messenger (ﷺ) said, "The sun and the moon are two signs amongst the signs of Allah. They do not eclipse because of someone's death or life. So when you see them, invoke Allah and pray till the eclipse is clear"

</details>

<details>
<summary><strong>Test 3: Eclipse on the day Ibrahim died (Hadiths 1043 / 1060)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), what happened on the day the Prophet's son Ibrahim died when the sun eclipsed?

**Agent Response:**

In Sahih al-Bukhari Book 16 (Eclipses), the reports state that on the day the Prophet’s son Ibrahim died, the sun eclipsed; the people said the eclipse had occurred because of Ibrahim’s death, but the Prophet ﷺ said that the sun and moon do not eclipse because of someone’s death or life, and commanded the people to pray and invoke Allah-until the eclipse clears in some reports. (Sahih al-Bukhari 1043, 1060, 1063; sahih-bukhari-16-eclipses.md, p.1)

---

### 1) Sahih al-Bukhari 1043 - Book 16, Hadith 4

**Narrator:** Narrated Al-Mughira bin Shu`ba  
**Reference:** Sahih al-Bukhari 1043 | In-book reference: Book 16, Hadith 4 | https://sunnah.com/bukhari:1043  
**Source page:** sahih-bukhari-16-eclipses.md, p.1

**English translation:**
> Narrated Al-Mughira bin Shu`ba:"The sun eclipsed in the lifetime of Allah's Messenger (ﷺ) on the day when (his son) Ibrahim died. So the people said that the sun had eclipsed because of the death of Ibrahim. Allah's Messenger (ﷺ) said, "The sun and the moon do not eclipse because of the death or life (i.e. birth) of someone. When you see the eclipse pray and invoke Allah

**Arabic text:**
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، قَالَ حَدَّثَنَا هَاشِمُ بْنُ الْقَاسِمِ، قَالَ حَدَّثَنَا شَيْبَانُ أَبُو مُعَاوِيَةَ، عَنْ زِيَادِ بْنِ عِلاَقَةَ، عَنِ الْمُغِيرَةِ بْنِ شُعْبَةَ، قَالَ كَسَفَتِ الشَّمْسُ عَلَى عَهْدِ رَسُولِ اللَّهِ صلى الله عليه وسلم يَوْمَ مَاتَ إِبْرَاهِيمُ، فَقَالَ النَّاسُ كَسَفَتِ الشَّمْسُ لِمَوْتِ إِبْرَاهِيمَ‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ إِنَّ الشَّمْسَ وَالْقَمَرَ لاَ يَنْكَسِفَانِ لِمَوْتِ أَحَدٍ وَلاَ لِحَيَاتِهِ، فَإِذَا رَأَيْتُمْ فَصَلُّوا وَادْعُوا اللَّهَ ‏"‏‏.‏

---

### 2) Sahih al-Bukhari 1060 - Book 16, Hadith 19

**Narrator:** Narrated Al-Mughira bin Shu`ba  
**Reference:** Sahih al-Bukhari 1060 | In-book reference: Book 16, Hadith 19 | https://sunnah.com/bukhari:1060  
**Source page:** sahih-bukhari-16-eclipses.md, p.1

**English translation:**
> Narrated Al-Mughira bin Shu`ba:On the day of Ibrahim's death, the sun eclipsed and the people said that the eclipse was due to the death of Ibrahim (the son of the Prophet). Allah's Messenger (ﷺ) said, "The sun and the moon are two signs amongst the signs of Allah. They do not eclipse because of someone's death or life. So when you see them, invoke Allah and pray till the eclipse is clear

**Arabic text:**
> حَدَّثَنَا أَبُو الْوَلِيدِ، قَالَ حَدَّثَنَا زَائِدَةُ، قَالَ حَدَّثَنَا زِيَادُ بْنُ عِلاَقَةَ، قَالَ سَمِعْتُ الْمُغِيرَةَ بْنَ شُعْبَةَ، يَقُولُ انْكَسَفَتِ الشَّمْسُ يَوْمَ مَاتَ إِبْرَاهِيمُ، فَقَالَ النَّاسُ انْكَسَفَتْ لِمَوْتِ إِبْرَاهِيمَ‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏ "‏ إِنَّ الشَّمْسَ وَالْقَمَرَ آيَتَانِ مِنْ آيَاتِ اللَّهِ، لاَ يَنْكَسِفَانِ لِمَوْتِ أَحَدٍ وَلاَ لِحَيَاتِهِ، فَإِذَا رَأَيْتُمُوهُمَا فَادْعُوا اللَّهَ وَصَلُّوا حَتَّى يَنْجَلِيَ ‏"‏‏.‏

---

### 3) Sahih al-Bukhari 1063 - Book 16, Hadith 22

**Narrator:** Narrated Abu Bakra  
**Reference:** Sahih al-Bukhari 1063 | In-book reference: Book 16, Hadith 22 | https://sunnah.com/bukhari:1063  
**Source page:** sahih-bukhari-16-eclipses.md, p.1


**English translation:**
> Narrated Abu Bakra:In the lifetime of Allah's Messenger (ﷺ) the sun eclipsed and he went out dragging his clothes till he reached the Mosque. The people gathered around him and he led them and offered two rak`at. When the sun (eclipse) cleared, he said, "The sun and the moon are two signs amongst the signs of Allah; they do not eclipse because of the death of someone, and so when an eclipse occurs, pray and invoke Allah till the eclipse is over." It happened that a son of the Prophet (ﷺ) called Ibrahim died on that day and the people were talking about that (saying that the eclipse was caused by his death)

**Arabic text:**
> حَدَّثَنَا أَبُو مَعْمَرٍ، قَالَ حَدَّثَنَا عَبْدُ الْوَارِثِ، قَالَ حَدَّثَنَا يُونُسُ، عَنِ الْحَسَنِ، عَنْ أَبِي بَكْرَةَ، قَالَ خَسَفَتِ الشَّمْسُ عَلَى عَهْدِ رَسُولِ اللَّهِ صلى الله عليه وسلم فَخَرَجَ يَجُرُّ رِدَاءَهُ حَتَّى انْتَهَى إِلَى الْمَسْجِدِ، وَثَابَ النَّاسُ إِلَيْهِ فَصَلَّى بِهِمْ رَكْعَتَيْنِ، فَانْجَلَتِ الشَّمْسُ فَقَالَ ‏ "‏ إِنَّ الشَّمْسَ وَالْقَمَرَ آيَتَانِ مِنْ آيَاتِ اللَّهِ، وَإِنَّهُمَا لاَ يَخْسِفَانِ لِمَوْتِ أَحَدٍ، وَإِذَا كَانَ ذَاكَ فَصَلُّوا وَادْعُوا حَتَّى يُكْشَفَ مَا بِكُمْ ‏"‏‏.‏ وَذَاكَ أَنَّ ابْنًا لِلنَّبِيِّ صلى الله عليه وسلم مَاتَ، يُقَالُ لَهُ إِبْرَاهِيمُ، فَقَالَ النَّاسُ فِي ذَاكَ‏.‏

</details>

<details>
<summary><strong>Test 4: Four bowings in two rak'at (Hadiths 1044 / 1046 / 1064)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), how many bowings (Ruku) and rakat did the Prophet perform during the eclipse prayer according to Aisha?

**Agent Response:**

According to Aisha, the Prophet ﷺ performed **four bowings (ruku)** in **two rak‘at** during the eclipse prayer.

### Evidence from Sahih al-Bukhari Book 16 - Eclipses

1. **Sahih al-Bukhari 1064**  
   - **Narrator:** Narrated Aisha  
   - **English translation:** “The Prophet (ﷺ) led us and performed four bowing in two rak`at during the solar eclipse and the first rak`a was longer”  
   - **Arabic text:**  
     ```text
     أَنَّ النَّبِيَّ صلى الله عليه وسلم صَلَّى بِهِمْ فِي كُسُوفِ الشَّمْسِ أَرْبَعَ رَكَعَاتٍ فِي سَجْدَتَيْنِ، الأَوَّلُ الأَوَّلُ أَطْوَلُ‏.‏
     ```
   - **Reference:** Sahih al-Bukhari 1064 | In-book reference: Book 16, Hadith 23 | https://sunnah.com/bukhari:1064 | sahih-bukhari-16-eclipses.md, p.1  

2. **Sahih al-Bukhari 1066**  
   - **Narrator:** Narrated `Aisha  
   - **English translation:** “In the eclipse prayer there are four bowing and four prostrations in two rak`at.”  
   - **Arabic text:**  
     ```text
     ثُمَّ يُعَاوِدُ الْقِرَاءَةَ فِي صَلاَةِ الْكُسُوفِ، أَرْبَعَ رَكَعَاتٍ فِي رَكْعَتَيْنِ وَأَرْبَعَ سَجَدَاتٍ‏.‏
     ```
   - **Reference:** Sahih al-Bukhari 1066 | In-book reference: Book 16, Hadith 24 | https://sunnah.com/bukhari:1066 | sahih-bukhari-16-eclipses.md, p.1

</details>

<details>
<summary><strong>Test 5: Announcement for Eclipse Prayer (Hadiths 1045 / 1051)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), what announcement was made when the sun eclipsed in the lifetime of the Prophet according to Abdullah bin Amr?

**Agent Response:**

According to **Sahih al-Bukhari 1045**, **Book 16 – Eclipses**, narrated by **`Abdullah bin `Amr**, when the sun eclipsed in the lifetime of the Prophet ﷺ:

> **“an announcement was made that a prayer was to be offered in congregation.”**  
> **Arabic:**  
> **نُودِيَ إِنَّ الصَّلاَةَ جَامِعَةٌ**

**Full relevant Arabic text:**  
> **لَمَّا كَسَفَتِ الشَّمْسُ عَلَى عَهْدِ رَسُولِ اللَّهِ صلى الله عليه وسلم نُودِيَ إِنَّ الصَّلاَةَ جَامِعَةٌ**

**English translation:**  
> **“When the sun eclipsed in the lifetime of Allah’s Messenger (ﷺ) an announcement was made that a prayer was to be offered in congregation.”**

**Reference:**  
- **Sahih al-Bukhari 1045**  
- **In-book reference:** Book 16, Hadith 6  
- **Source page:** *sahih-bukhari-16-eclipses.md, p.1*  
- **Link:** https://sunnah.com/bukhari:1045  

A closely related report from **`Abdullah bin `Amr** in **Sahih al-Bukhari 1051** also states:

> **“and an announcement was made that the prayer was to be held in congregation.”**  
> **Arabic:**  
> **نُودِيَ إِنَّ الصَّلاَةَ جَامِعَةٌ**

**Reference:**  
- **Sahih al-Bukhari 1051**  
- **In-book reference:** Book 16, Hadith 11  
- **Source page:** *sahih-bukhari-16-eclipses.md, p.1*

</details>

<details>
<summary><strong>Test 6: Jewess & punishment of the grave (Hadiths 1050 / 1056)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), what happened when a Jewess visited Aisha and mentioned the punishment of the grave?

**Agent Response:**

According to the retrieved passages from **Sahih al-Bukhari, Book 16 - Eclipses (كتاب الكسوف)**, when a Jewess came to **`Aisha** and mentioned the punishment of the grave, **`Aisha asked the Prophet (ﷺ) whether people are punished in their graves**, and the Prophet (ﷺ) **sought refuge with Allah from that**, indicating an affirmative reply. Later, when the sun eclipsed, the Prophet (ﷺ) led the eclipse prayer, and after finishing he **ordered the people to seek refuge with Allah from the punishment of the grave**.

---

## 1. Sahih al-Bukhari 1050

**Hadith number:** Sahih al-Bukhari 1050  
**Book:** 16 - Eclipses (كتاب الكسوف)  
**In-book reference:** Book 16, Hadith 10  
**Narrator:** Narrated `Amra bint `Abdur-Rahman, from `Aisha, the wife of the Prophet (ﷺ)  
**Reference:** Sahih al-Bukhari 1050 | In-book reference: Book 16, Hadith 10 | https://sunnah.com/bukhari:1050  
**Source page:** `sahih-bukhari-16-eclipses.md, p.1`

### English translation
> Narrated `Amra bint `Abdur-Rahman:A Jewess came to ask `Aisha (the wife of the Prophet) about something. She said to her, "May Allah give you refuge from the punishment of the grave." So `Aisha ' asked Allah's Messenger (ﷺ) "Would the people be punished in their graves?" Allah's Messenger (ﷺ) after seeking refuge with Allah from the punishment of the grave (and thus replied in the affirmative). Then one day, Allah's Messenger (ﷺ) rode to go to some place but the sun eclipsed. He returned in the forenoon and passed through the rear of the dwellings (of his wives) and stood for the (eclipse) prayer, and the people stood behind him. He stood up for a long period and then performed a prolonged bowing which was shorter than the first bowing. Then he raised his head and prostrated. Then he stood up (for the second rak`a) for a long while but the standing was shorter than that of the first rak`a. Then he performed a prolonged bowing which was shorter than the first one. Then he raised his head and prostrated. Then he stood up for a long time but shorter than the first. Then he performed a prolonged bowing but shorter than the first. Then he raised his head and prostrated and finished the prayer and (then delivered the sermon and) said as much as Allah wished. And then he ordered the people to seek refuge with Allah from the punishment of the grave

### Arabic text
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، عَنْ مَالِكٍ، عَنْ يَحْيَى بْنِ سَعِيدٍ، عَنْ عَمْرَةَ بِنْتِ عَبْدِ الرَّحْمَنِ، عَنْ عَائِشَةَ، زَوْجِ النَّبِيِّ صلى الله عليه وسلم أَنَّ يَهُودِيَّةً جَاءَتْ تَسْأَلُهَا فَقَالَتْ لَهَا أَعَاذَكِ اللَّهُ مِنْ عَذَابِ الْقَبْرِ‏.‏ فَسَأَلَتْ عَائِشَةُ ـ رضى الله عنها ـ رَسُولَ اللَّهِ صلى الله عليه وسلم أَيُعَذَّبُ النَّاسُ فِي قُبُورِهِمْ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم عَائِذًا بِاللَّهِ مِنْ ذَلِكَ‏.‏ ثُمَّ رَكِبَ رَسُولُ اللَّهِ صلى الله عليه وسلم ذَاتَ غَدَاةٍ مَرْكَبًا، فَخَسَفَتِ الشَّمْسُ، فَرَجَعَ ضُحًى، فَمَرَّ رَسُولُ اللَّهِ صلى الله عليه وسلم بَيْنَ ظَهْرَانَىِ الْحُجَرِ، ثُمَّ قَامَ يُصَلِّي، وَقَامَ النَّاسُ وَرَاءَهُ، فَقَامَ قِيَامًا طَوِيلاً، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، ثُمَّ رَفَعَ فَقَامَ قِيَامًا طَوِيلاً، وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ رَفَعَ فَسَجَدَ، ثُمَّ قَامَ فَقَامَ قِيَامًا طَوِيلاً، وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ قَامَ قِيَامًا طَوِيلاً وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ رَفَعَ فَسَجَدَ وَانْصَرَفَ، فَقَالَ مَا شَاءَ اللَّهُ أَنْ يَقُولَ، ثُمَّ أَمَرَهُمْ أَنْ يَتَعَوَّذُوا مِنْ عَذَابِ الْقَبْرِ‏.‏

**Source for the above Arabic and English:** `sahih-bukhari-16-eclipses.md, p.1`

---

## 2. Parallel report: Sahih al-Bukhari 1056

**Hadith number:** Sahih al-Bukhari 1056  
**Book:** 16 - Eclipses (كتاب الكسوف)  
**In-book reference:** Book 16, Hadith 15  
**Narrator:** Narrated `Amra bint `Abdur-Rahman, from `Aisha  
**Reference:** Sahih al-Bukhari 1056 | In-book reference: Book 16, Hadith 15 | https://sunnah.com/bukhari:1056  
**Source page:** `sahih-bukhari-16-eclipses.md, p.1`

### English translation
> Narrated `Amra bint `Abdur-Rahman:A Jewess came to `Aisha to ask her about something and then she said, "May Allah give you refuge from the punishment of the grave." So `Aisha asked Allah's Messenger (ﷺ), "Would the people be punished in their graves?" Allah's Messenger (ﷺ) asked Allah's refuge from the punishment of the grave (indicating an affirmative reply). Then one day Allah's Messenger (ﷺ) rode (to leave for some place) but the sun eclipsed. He returned on the forenoon and passed through the rear of the dwellings (of his wives) and stood up and started offering the (eclipse) prayer and the people stood behind him. He stood for a long period and then performed a long bowing and then stood straight for a long period which was shorter than that of the first standing, then he performed a prolonged bowing which was shorter than the first bowing, then he raised his head and prostrated for a long time and then stood up (for the second rak`a) for a long while, but the standing was shorter than the standing of the first rak`a. Then he performed a prolonged bowing which was shorter than that of the first one. He then stood up for a long time but shorter than the first, then again performed a long bowing which was shorter than the first and then prostrated for a shorter while than that of the first prostration. Then he finished the prayer and delivered the sermon and) said what Allah wished; and ordered the people to seek refuge with Allah from the punishment of the grave

### Arabic text
> حَدَّثَنَا إِسْمَاعِيلُ، قَالَ حَدَّثَنِي مَالِكٌ، عَنْ يَحْيَى بْنِ سَعِيدٍ، عَنْ عَمْرَةَ بِنْتِ عَبْدِ الرَّحْمَنِ، عَنْ عَائِشَةَ ـ رضى الله عنها أَنَّ يَهُودِيَّةً، جَاءَتْ تَسْأَلُهَا فَقَالَتْ أَعَاذَكِ اللَّهُ مِنْ عَذَابِ الْقَبْرِ‏.‏ فَسَأَلَتْ عَائِشَةُ رَسُولَ اللَّهِ صلى الله عليه وسلم أَيُعَذَّبُ النَّاسُ فِي قُبُورِهِمْ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم عَائِذًا بِاللَّهِ مِنْ ذَلِكَ‏.‏ ثُمَّ رَكِبَ رَسُولُ اللَّهِ صلى الله عليه وسلم ذَاتَ غَدَاةٍ مَرْكَبًا، فَكَسَفَتِ الشَّمْسُ فَرَجَعَ ضُحًى، فَمَرَّ رَسُولُ اللَّهِ صلى الله عليه وسلم بَيْنَ ظَهْرَانَىِ الْحُجَرِ، ثُمَّ قَامَ فَصَلَّى، وَقَامَ النَّاسُ وَرَاءَهُ، فَقَامَ قِيَامًا طَوِيلاً، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، ثُمَّ رَفَعَ فَقَامَ قِيَامًا طَوِيلاً، وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ رَفَعَ فَسَجَدَ سُجُودًا طَوِيلاً ثُمَّ قَامَ فَقَامَ قِيَامًا طَوِيلاً، وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ قَامَ قِيَامًا طَوِيلاً، وَهْوَ دُونَ الْقِيَامِ الأَوَّلِ، ثُمَّ رَكَعَ رُكُوعًا طَوِيلاً، وَهْوَ دُونَ الرُّكُوعِ الأَوَّلِ، ثُمَّ سَجَدَ وَهْوَ دُونَ السُّجُودِ الأَوَّلِ، ثُمَّ انْصَرَفَ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم مَا شَاءَ اللَّهُ أَنْ يَقُولَ، ثُمَّ أَمَرَهُمْ أَنْ يَتَعَوَّذُوا مِنْ عَذَابِ الْقَبْرِ

**Source for the above Arabic and English:** `sahih-bukhari-16-eclipses.md, p.1`

---

## Summary of what happened

1. **A Jewess came to `Aisha to ask about something**, and she said to `Aisha:  
   **“May Allah give you refuge from the punishment of the grave.”**  
   *Cited from Sahih al-Bukhari 1050 and 1056, `sahih-bukhari-16-eclipses.md, p.1.*

2. **`Aisha then asked Allah’s Messenger (ﷺ):**  
   **“Would the people be punished in their graves?”**  
   *Cited from Sahih al-Bukhari 1050 and 1056, `sahih-bukhari-16-eclipses.md, p.1.*

3. **Allah’s Messenger (ﷺ) sought refuge with Allah from that**, which the retrieved translation explains as indicating an affirmative reply to the question about punishment in the grave.  
   *Cited from Sahih al-Bukhari 1050 and 1056, `sahih-bukhari-16-eclipses.md, p.1.*

4. **Later, the sun eclipsed**, and the Prophet (ﷺ) returned in the forenoon, passed through the rear of the dwellings of his wives, and led the people in the eclipse prayer with prolonged standing and bowing.  
   *Cited from Sahih al-Bukhari 1050 and 1056, `sahih-bukhari-16-eclipses.md, p.1.*

5. **After finishing the prayer and delivering the sermon**, the Prophet (ﷺ) **ordered the people to seek refuge with Allah from the punishment of the grave**.  
   *Cited from Sahih al-Bukhari 1050 and 1056, `sahih-bukhari-16-eclipses.md, p.1.*

</details>

<details>
<summary><strong>Test 7: Freeing slaves during solar eclipse (Hadith 1054)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), what did Asma report the Prophet ordered people to do regarding slaves during the solar eclipse?

**Agent Response:**

In Sahih al-Bukhari Book 16 (Eclipses), Asma reported that the Prophet ﷺ ordered people to manumit/free slaves during the solar eclipse.

**English translation:**  
“Narrated Asma: No doubt the Prophet (ﷺ) ordered people to manumit slaves during the solar eclipse.”

**Arabic text:**  
حَدَّثَنَا رَبِيعُ بْنُ يَحْيَى، قَالَ حَدَّثَنَا زَائِدَةُ، عَنْ هِشَامٍ، عَنْ فَاطِمَةَ، عَنْ أَسْمَاءَ، قَالَتْ لَقَدْ أَمَرَ النَّبِيُّ صلى الله عليه وسلم بِالْعَتَاقَةِ فِي كُسُوفِ الشَّمْسِ‏.‏

**Narrator:** Asma  
**Hadith number:** Sahih al-Bukhari 1054  
**In-book reference:** Book 16, Hadith 14  
**Reference:** Sahih al-Bukhari 1054 | https://sunnah.com/bukhari:1054 | (sahih-bukhari-16-eclipses.md, p.1)

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay query (Abu Musa / Hour, Hadith 1059)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Kusuf (Book 16), apakah yang dilakukan oleh Nabi ketika berlaku gerhana matahari kerana bimbang ia adalah Hari Kiamat menurut riwayat Abu Musa? Sertakan teks Arab dan rujukan.

**Agent Response:**

Menurut riwayat **Abu Musa** dalam **Sahih al-Bukhari, Kitab al-Kusuf (Book 16), Hadith 1059 / In-book reference: Book 16, Hadith 18**, apabila berlaku gerhana matahari, Nabi ﷺ bangun dengan rasa takut kerana bimbang ia adalah Hari Kiamat, lalu beliau pergi ke Masjid dan mengerjakan solat dengan qiyam, rukuk, dan sujud yang paling panjang yang pernah dilihat oleh Abu Musa. Selepas itu, Nabi ﷺ bersabda bahawa tanda-tanda itu bukan kerana kematian atau kehidupan seseorang, tetapi Allah menakutkan hamba-hamba-Nya dengannya, maka apabila melihatnya hendaklah berzikir, berdoa, dan memohon ampunan.

**Teks Arab (exact):**

حَدَّثَنَا مُحَمَّدُ بْنُ الْعَلاَءِ، قَالَ حَدَّثَنَا أَبُو أُسَامَةَ، عَنْ بُرَيْدِ بْنِ عَبْدِ اللَّهِ، عَنْ أَبِي بُرْدَةَ، عَنْ أَبِي مُوسَى، قَالَ خَسَفَتِ الشَّمْسُ، فَقَامَ النَّبِيُّ صلى الله عليه وسلم فَزِعًا، يَخْشَى أَنْ تَكُونَ السَّاعَةُ، فَأَتَى الْمَسْجِدَ، فَصَلَّى بِأَطْوَلِ قِيَامٍ وَرُكُوعٍ وَسُجُودٍ رَأَيْتُهُ قَطُّ يَفْعَلُهُ وَقَالَ ‏ "‏ هَذِهِ الآيَاتُ الَّتِي يُرْسِلُ اللَّهُ لاَ تَكُونُ لِمَوْتِ أَحَدٍ وَلاَ لِحَيَاتِهِ، وَلَكِنْ يُخَوِّفُ اللَّهُ بِهِ عِبَادَهُ، فَإِذَا رَأَيْتُمْ شَيْئًا مِنْ ذَلِكَ فَافْزَعُوا إِلَى ذِكْرِهِ وَدُعَائِهِ وَاسْتِغْفَارِهِ ‏"‏‏.‏

**English translation (exact):**

Narrated Abu Musa:
The sun eclipsed and the Prophet (ﷺ) got up, being afraid that it might be the Hour (i.e. Day of Judgment). He went to the Mosque and offered the prayer with the longest Qiyam, bowing and prostration that I had ever seen him doing. Then he said, "These signs which Allah sends do not occur because of the life or death of somebody, but Allah makes His worshipers afraid by them. So when you see anything thereof, proceed to remember Allah, invoke Him and ask for His forgiveness

**Narrator:** Abu Musa  
**Hadith number:** Sahih al-Bukhari 1059  
**In-book reference:** Book 16, Hadith 18  
**Reference:** https://sunnah.com/bukhari:1059  
**Source file/page:** (sahih-bukhari-16-eclipses.md, p.1)

</details>

<details>
<summary><strong>Test 9: End boundary (Reciting aloud in Eclipse Prayer, Hadith 1066)</strong></summary>

**Query:** In Sahih al-Bukhari Book 16 (Eclipses), did the Prophet recite the Quran aloud during the eclipse prayer according to Aisha (Hadith 1066)? Include Arabic and citation.

**Agent Response:**

Yes. According to `Aisha in Sahih al-Bukhari 1066, the Prophet ﷺ recited the Qur’an aloud during the eclipse prayer.

**Exact Arabic text:**

> حَدَّثَنَا مُحَمَّدُ بْنُ مِهْرَانَ، قَالَ حَدَّثَنَا الْوَلِيدُ، قَالَ أَخْبَرَنَا ابْنُ نَمِرٍ، سَمِعَ ابْنَ شِهَابٍ، عَنْ عُرْوَةَ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ جَهَرَ النَّبِيُّ صلى الله عليه وسلم فِي صَلاَةِ الْخُسُوفِ بِقِرَاءَتِهِ، فَإِذَا فَرَغَ مِنْ قِرَاءَتِهِ كَبَّرَ فَرَكَعَ، وَإِذَا رَفَعَ مِنَ الرَّكْعَةِ قَالَ سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ، رَبَّنَا وَلَكَ الْحَمْدُ‏.‏ ثُمَّ يُعَاوِدُ الْقِرَاءَةَ فِي صَلاَةِ الْكُسُوفِ، أَرْبَعَ رَكَعَاتٍ فِي رَكْعَتَيْنِ وَأَرْبَعَ سَجَدَاتٍ‏.‏ وَقَالَ الأَوْزَاعِيُّ وَغَيْرُهُ سَمِعْتُ الزُّهْرِيَّ، عَنْ عُرْوَةَ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ أَنَّ الشَّمْسَ، خَسَفَتْ عَلَى عَهْدِ رَسُولِ اللَّهِ صلى الله عليه وسلم فَبَعَثَ مُنَادِيًا بِالصَّلاَةُ جَامِعَةٌ، فَتَقَدَّمَ فَصَلَّى أَرْبَعَ رَكَعَاتٍ فِي رَكْعَتَيْنِ وَأَرْبَعَ سَجَدَاتٍ‏.‏ وَأَخْبَرَنِي عَبْدُ الرَّحْمَنِ بْنُ نَمِرٍ سَمِعَ ابْنَ شِهَابٍ مِثْلَهُ‏.‏ قَالَ الزُّهْرِيُّ فَقُلْتُ مَا صَنَعَ أَخُوكَ ذَلِكَ، عَبْدُ اللَّهِ بْنُ الزُّبَيْرِ مَا صَلَّى إِلاَّ رَكْعَتَيْنِ مِثْلَ الصُّبْحِ إِذْ صَلَّى بِالْمَدِينَةِ‏.‏ قَالَ أَجَلْ، إِنَّهُ أَخْطَأَ السُّنَّةَ‏.‏ تَابَعَهُ سُفْيَانُ بْنُ حُسَيْنٍ وَسُلَيْمَانُ بْنُ كَثِيرٍ عَنِ الزُّهْرِيِّ فِي الْجَهْرِ‏.‏

**English translation:**

> Narrated `Aisha: The Prophet (ﷺ) recited (the Qur'an) aloud during the eclipse prayer and when he had finished the eclipse prayer he said the Takbir and bowed. When he stood straight from bowing he would say "Sami 'allahu liman hamidah Rabbana wa laka l-hamd." And he would again start reciting. In the eclipse prayer there are four bowing and four prostrations in two rak`at. Al-Auza'i and others said that they had heard Az-Zuhri from 'Urwa from `Aisha saying, "In the lifetime of Allah's Messenger (ﷺ) the sun eclipsed, and he made a person to announce: 'Prayer in congregation.' He led the prayer and performed four bowing and four prostrations in two rak`at." Narrated Al-Walid that `Abdur-Rahman bin Namir had informed him that he had heard the same. Ibn Shihab heard the same. Az-Zuhri said, "I asked ('Urwa), 'What did your brother `Abdullah bin Az-Zubair do? He prayed two rak`at (of the eclipse prayer) like the morning prayer, when he offered the (eclipse) prayer in Medina.' 'Urwa replied that he had missed (i.e. did not pray according to) the Prophet's tradition." Sulaiman bin Kathir and Sufyan bin Husain narrated from Az-Zuhri that the prayer for the eclipse used to be offered with loud recitation

**Narrator:** `Aisha  
**Hadith number:** Sahih al-Bukhari 1066  
**In-book reference:** Book 16, Hadith 24  
**Reference:** https://sunnah.com/bukhari:1066  
**Source/page:** sahih-bukhari-16-eclipses.md, p.1

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 17: Prostration During Recital of Qur'an)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when the Prophet recited Surat An-Najm and prostrated along with Muslims and pagans?

**Agent Response:**

I don’t have that in the knowledge base.

The retrieved passages do not include Sahih al-Bukhari Book 17 or the narration about the Prophet reciting Surat An-Najm and prostrating with Muslims and pagans. The available retrieved material is from:

- Sahih al-Bukhari, Book 4: Ablutions, Hadith 240 (sahih-bukhari-04-wudu.md, p. 106)
- Sahih al-Bukhari, Book 10: Call to Prayers, Hadith 690 (sahih-bukhari-10-adhan.md, p. 84)
- Sahih al-Bukhari, Book 10: Call to Prayers, Hadith 820 (sahih-bukhari-10-adhan.md, p. 216)
- Sahih al-Bukhari, Book 10: Call to Prayers, Hadith 801 (sahih-bukhari-10-adhan.md, p. 196)
- Sahih al-Bukhari, Book 10: Call to Prayers, Hadith 747 (sahih-bukhari-10-adhan.md, p. 141)
- Sahih al-Bukhari, Book 10: Call to Prayers, Hadith 811 (sahih-bukhari-10-adhan.md, p. 208)

There is also a fragment mentioning someone prostrating behind Abul-Qasim, the Prophet, when he recited “that Sura” (sahih-bukhari-10-adhan.md, p. 84), but it does not identify Surat An-Najm or mention Muslims and pagans prostrating.

</details>
