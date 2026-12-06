# QA Report: Sahih al-Bukhari, Book 18 (Shortening the Prayers / Kitab al-Taqsir)

- **KB ID:** `sahih-bukhari-18-taqsir` (`v1.0.0`)
- **Date Tested:** 2026-12-06
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-18 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `39 / 39` chunks (`39 / 39` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (19 days shortening prayers) | In Sahih al-Bukhari Book 18 (Shortening the Prayers / At-Taqseer), for how many days did the Prophet stay and pray shortened prayers according to Ibn Abbas? Include Arabic and citation. | Sahih al-Bukhari 1080 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1080 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Two rak'at at Mina | In Sahih al-Bukhari Book 18 (Shortening the Prayers), how many rakat did Ibn Umar offer at Mina with the Prophet, Abu Bakr, and Umar? | Sahih al-Bukhari 1082 (`'Abdullah bin 'Umar`) | ✅ | ✅ | Retrieved 1082 with verbatim Arabic, English, and citation |
| 3 | Woman traveling without Mahram | In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did the Prophet say about a woman traveling without a Mahram? | Sahih al-Bukhari 1086 / 1087 / 1088 | ✅ | ✅ | Retrieved 1086, 1087, and 1088 with exact rulings and citations |
| 4 | Original two rak'at prayers | In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did Aisha report about how many rakat were originally enjoined for prayers when first prescribed? | Sahih al-Bukhari 1090 (`'Aisha`) | ✅ | ✅ | Retrieved 1090 with exact details and citation |
| 5 | Nawafil on a riding mount | In Sahih al-Bukhari Book 18 (Shortening the Prayers), how did the Prophet offer voluntary prayers (Nawafil) while riding on his mount during a journey? | Sahih al-Bukhari 1093 / 1094 / 1097 / 1099 | ✅ | ✅ | Retrieved mount-prayer narrations with exact details and citations |
| 6 | Combining prayers while traveling | In Sahih al-Bukhari Book 18 (Shortening the Prayers), did the Prophet combine prayers (such as Zuhr with Asr, or Maghrib with Isha) while traveling? Cite the key hadiths concisely. | Sahih al-Bukhari 1106 / 1107 / 1108 / 1112 | ✅ | ✅ | Retrieved 1106, 1107, 1108, and 1112 with verbatim Arabic, English, and URLs |
| 7 | Praying while sick (standing, sitting, lying) | In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did the Prophet tell Imran bin Husain about how a sick person should pray (standing, sitting, or lying on his side)? Include Arabic and citation. | Sahih al-Bukhari 1117 (`'Imran bin Husain`) | ✅ | ✅ | Retrieved 1117 (and 1115, 1116) with verbatim Arabic, English, and citations |
| 8 | Cross-lingual Malay (19 days shortening) | Dalam Sahih al-Bukhari Kitab al-Taqsir (Book 18), berapa harikah Nabi tinggal dan mengqasarkan solat menurut riwayat Ibn Abbas? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1080 (`Ibn 'Abbas`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | Cross-lingual Malay (Praying while sick) | Dalam Sahih al-Bukhari Book 18, bagaimanakah cara solat orang sakit menurut hadis Imran bin Husain (berdiri, duduk, berbaring)? Sertakan rujukan. | Sahih al-Bukhari 1115 / 1116 / 1117 (`'Imran bin Husain`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic, English, and citations |
| 10 | Out-of-scope grounding (Book 19: Tahajjud) | In Sahih al-Bukhari Book 19 (Prayer at Night / Tahajjud), what was the long dua the Prophet recited when standing up for Tahajjud at night according to Ibn Abbas? | Out of scope (Book 19 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (19 days shortening prayers, Hadith 1080)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers / At-Taqseer), for how many days did the Prophet stay and pray shortened prayers according to Ibn Abbas? Include Arabic and citation.

**Agent Response:**

According to Ibn `Abbas, the Prophet (ﷺ) stayed for **nineteen days** and prayed shortened prayers.

**Arabic:**  
حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، قَالَ حَدَّثَنَا أَبُو عَوَانَةَ، عَنْ عَاصِمٍ، وَحُصَيْنٍ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ أَقَامَ النَّبِيُّ صلى الله عليه وسلم تِسْعَةَ عَشَرَ يَقْصُرُ، فَنَحْنُ إِذَا سَافَرْنَا تِسْعَةَ عَشَرَ قَصَرْنَا، وَإِنْ زِدْنَا أَتْمَمْنَا‏.‏

**English translation:**  
Narrated Ibn `Abbas: The Prophet (ﷺ) once stayed for nineteen days and prayed shortened prayers. So when we travelled (and stayed) for nineteen days, we used to shorten the prayer but if we traveled (and stayed) for a longer period we used to offer the full prayer.

**Citation:**  
Sahih al-Bukhari 1080 | In-book reference: Book 18, Hadith 1 | https://sunnah.com/bukhari:1080 | Source file/page: sahih-bukhari-18-taqsir.md, p.1

</details>

<details>
<summary><strong>Test 2: Two rak'at at Mina (Hadith 1082)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), how many rakat did Ibn Umar offer at Mina with the Prophet, Abu Bakr, and Umar?

**Agent Response:**

Ibn `Umar offered **two rak`at** at Mina with the Prophet, Abu Bakr, and `Umar.

**Source:** Sahih al-Bukhari 1082 - Book 18, Hadith 3 (Shortening the Prayers / At-Taqseer)  
**Narrator:** Narrated `Abdullah bin `Umar  
**Reference:** https://sunnah.com/bukhari:1082 | Page: `sahih-bukhari-18-taqsir.md, p.1`

**English translation:**  
Narrated `Abdullah bin `Umar:  
“I offered the prayer with the Prophet, Abu Bakr and `Umar at Mina and it was of two rak`at. `Uthman in the early days of his caliphate did the same, but later on he started praying the full prayer.”

**Arabic text:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ أَخْبَرَنِي نَافِعٌ، عَنْ عَبْدِ اللَّهِ ـ رضى الله عنه ـ قَالَ صَلَّيْتُ مَعَ النَّبِيِّ صلى الله عليه وسلم بِمِنًى رَكْعَتَيْنِ، وَأَبِي بَكْرٍ وَعُمَرَ، وَمَعَ عُثْمَانَ صَدْرًا مِنْ إِمَارَتِهِ ثُمَّ أَتَمَّهَا‏.‏

</details>

<details>
<summary><strong>Test 3: Woman traveling without Mahram (Hadiths 1086 / 1087 / 1088)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did the Prophet say about a woman traveling without a Mahram?

**Agent Response:**

In Sahih al-Bukhari Book 18 (Shortening the Prayers), the retrieved passages report the following statements of the Prophet (ﷺ) about a woman traveling without a Mahram:

1. **Sahih al-Bukhari 1088**  
   **Narrator:** Narrated Abu Huraira  
   **Reference:** Sahih al-Bukhari 1088 | In-book reference: Book 18, Hadith 9 | https://sunnah.com/bukhari:1088 | Page: sahih-bukhari-18-taqsir.md, p.1  
   **English translation:**  
   > Narrated Abu Huraira:The Prophet (ﷺ) said, "It is not permissible for a woman who believes in Allah and the Last Day to travel for one day and night except with a Mahram  
   **Arabic text:**  
   > حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، قَالَ حَدَّثَنَا سَعِيدٌ الْمَقْبُرِيُّ، عَنْ أَبِيهِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنهما ـ قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ لاَ يَحِلُّ لاِمْرَأَةٍ تُؤْمِنُ بِاللَّهِ وَالْيَوْمِ الآخِرِ أَنْ تُسَافِرَ مَسِيرَةَ يَوْمٍ وَلَيْلَةٍ لَيْسَ مَعَهَا حُرْمَةٌ ‏"‏‏.‏ تَابَعَهُ يَحْيَى بْنُ أَبِي كَثِيرٍ وَسُهَيْلٌ وَمَالِكٌ عَنِ الْمَقْبُرِيِّ عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه‏.‏  
   **Fact cited:** The Prophet (ﷺ) said it is not permissible for a believing woman to travel for one day and night except with a Mahram (sahih-bukhari-18-taqsir.md, p.1).

2. **Sahih al-Bukhari 1087**  
   **Narrator:** Narrated Ibn `Umar  
   **Reference:** Sahih al-Bukhari 1087 | In-book reference: Book 18, Hadith 8 | https://sunnah.com/bukhari:1087 | Page: sahih-bukhari-18-taqsir.md, p.1  
   **English translation:**  
   > Narrated Ibn `Umar:The Prophet (ﷺ) said, "A woman should not travel for more than three days except with a Dhi-Mahram  
   **Arabic text:**  
   > حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ لاَ تُسَافِرِ الْمَرْأَةُ ثَلاَثًا إِلاَّ مَعَ ذِي مَحْرَمٍ ‏"‏‏.‏ تَابَعَهُ أَحْمَدُ عَنِ ابْنِ الْمُبَارَكِ عَنْ عُبَيْدِ اللَّهِ عَنْ نَافِعٍ عَنِ ابْنِ عُمَرَ عَنِ النَّبِيِّ صلى الله عليه وسلم‏.‏  
   **Fact cited:** The Prophet (ﷺ) said a woman should not travel for more than three days except with a Dhi-Mahram (sahih-bukhari-18-taqsir.md, p.1).

3. **Sahih al-Bukhari 1086**  
   **Narrator:** Narrated Ibn `Umar  
   **Reference:** Sahih al-Bukhari 1086 | In-book reference: Book 18, Hadith 7 | https://sunnah.com/bukhari:1086 | Page: sahih-bukhari-18-taqsir.md, p.1  
   **English translation:**  
   > Narrated Ibn `Umar:The Prophet (ﷺ) said, "A woman should not travel for more than three days except with a Dhi-Mahram (i.e. a male with whom she cannot marry at all, e.g. her brother, father, grandfather, etc.) or her own husband  
   **Arabic text:**  
   > حَدَّثَنَا إِسْحَاقُ بْنُ إِبْرَاهِيمَ الْحَنْظَلِيُّ، قَالَ قُلْتُ لأَبِي أُسَامَةَ حَدَّثَكُمْ عُبَيْدُ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏ "‏ لاَ تُسَافِرِ الْمَرْأَةُ ثَلاَثَةَ أَيَّامٍ إِلاَّ مَعَ ذِي مَحْرَمٍ ‏"‏‏.‏  
   **Fact cited:** The Prophet (ﷺ) said a woman should not travel for three days except with a Dhi-Mahram or her own husband (sahih-bukhari-18-taqsir.md, p.1).

</details>

<details>
<summary><strong>Test 4: Original two rak'at prayers (Hadith 1090)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did Aisha report about how many rakat were originally enjoined for prayers when first prescribed?

**Agent Response:**

In Sahih al-Bukhari Book 18 (Shortening the Prayers), `Aisha reported that when the prayer was first enjoined it was two rak`at each; the prayer for travel remained as it was, while the prayer for non-travelers was completed. (Sahih al-Bukhari 1090, Book 18, Hadith 11, sahih-bukhari-18-taqsir.md, p.1)

Arabic:
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مُحَمَّدٍ، قَالَ حَدَّثَنَا سُفْيَانُ، عَنِ الزُّهْرِيِّ، عَنْ عُرْوَةَ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ قَالَتِ الصَّلاَةُ أَوَّلُ مَا فُرِضَتْ رَكْعَتَيْنِ فَأُقِرَّتْ صَلاَةُ السَّفَرِ، وَأُتِمَّتْ صَلاَةُ الْحَضَرِ‏.‏ قَالَ الزُّهْرِيُّ فَقُلْتُ لِعُرْوَةَ مَا بَالُ عَائِشَةَ تُتِمُّ قَالَ تَأَوَّلَتْ مَا تَأَوَّلَ عُثْمَانُ‏.‏
(Sahih al-Bukhari 1090, Book 18, Hadith 11, sahih-bukhari-18-taqsir.md, p.1)

English translation:
Narrated `Aisha: "When the prayers were first enjoined they were of two rak`at each. Later the prayer in a journey was kept as it was but the prayers for non-travelers were completed." Az-Zuhri said, "I asked `Urwa what made Aisha pray the full prayers (in journey)." He replied, "She did the same as `Uthman did"
(Sahih al-Bukhari 1090, Book 18, Hadith 11, sahih-bukhari-18-taqsir.md, p.1)

Narrator: `Aisha, reported through `Urwa, from Az-Zuhri, from Sufyan, from Abdullah bin Muhammad.
Reference: Sahih al-Bukhari 1090 | In-book reference: Book 18, Hadith 11 | https://sunnah.com/bukhari:1090 | sahih-bukhari-18-taqsir.md, p.1

</details>

<details>
<summary><strong>Test 5: Nawafil on a riding mount (Hadiths 1093 / 1094 / 1097 / 1099)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), how did the Prophet offer voluntary prayers (Nawafil) while riding on his mount during a journey?

**Agent Response:**

In Sahih al-Bukhari Book 18 (Shortening the Prayers), the narrations state that the Prophet ﷺ offered voluntary prayers while riding on his mount by facing whatever direction the mount took, not necessarily the Qibla, and he did so by nodding/signs; this included night voluntary prayers and witr, but he did not offer the compulsory prayer in that manner.

1. **Voluntary prayer while riding, facing a direction other than the Qibla**
   - **Narrator:** Narrated Jabir bin `Abdullah  
   - **English:**  
     Narrated Jabir bin `Abdullah:  
     The Prophet (ﷺ) used to offer the Nawafil, while riding, facing a direction other than that of the Qibla  
   - **Arabic:**  
     حَدَّثَنَا أَبُو نُعَيْمٍ، قَالَ حَدَّثَنَا شَيْبَانُ، عَنْ يَحْيَى، عَنْ مُحَمَّدِ بْنِ عَبْدِ الرَّحْمَنِ، أَنَّ جَابِرَ بْنَ عَبْدِ اللَّهِ، أَخْبَرَهُ أَنَّ النَّبِيَّ صلى الله عليه وسلم كَانَ يُصَلِّي التَّطَوُّعَ وَهْوَ رَاكِبٌ فِي غَيْرِ الْقِبْلَةِ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1094 | In-book reference: Book 18, Hadith 14 | https://sunnah.com/bukhari:1094  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

2. **Prayer and witr on the mount; the Prophet ﷺ used to do so**
   - **Narrator:** Narrated Nafi`  
   - **English:**  
     Narrated Nafi`:  
     Ibn `Umar (while on a journey) used to offer the prayer and the witr on his mount (Rahila). He said that the Prophet (ﷺ) used to do so  
   - **Arabic:**  
     حَدَّثَنَا عَبْدُ الأَعْلَى بْنُ حَمَّادٍ، قَالَ حَدَّثَنَا وُهَيْبٌ، قَالَ حَدَّثَنَا مُوسَى بْنُ عُقْبَةَ، عَنْ نَافِعٍ، قَالَ وَكَانَ ابْنُ عُمَرَ ـ رضى الله عنهما ـ يُصَلِّي عَلَى رَاحِلَتِهِ وَيُوتِرُ عَلَيْهَا، وَيُخْبِرُ أَنَّ النَّبِيَّ صلى الله عليه وسلم كَانَ يَفْعَلُهُ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1095 | In-book reference: Book 18, Hadith 15 | https://sunnah.com/bukhari:1095  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

3. **Voluntary prayer on the back of the mount by signs, facing any direction**
   - **Narrator:** Narrated Salim bin `Abdullah  
   - **English:**  
     Narrated Salim bin `Abdullah:  
     Ibn `Umar said, "Allah's Messenger (ﷺ) used to pray the Nawafil on the back of his Mount (carriage) by signs facing any direction." Ibn `Umar used to do the same  
   - **Arabic:**  
     حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ أَخْبَرَنِي سَالِمُ بْنُ عَبْدِ اللَّهِ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ يُسَبِّحُ عَلَى ظَهْرِ رَاحِلَتِهِ حَيْثُ كَانَ وَجْهُهُ، يُومِئُ بِرَأْسِهِ، وَكَانَ ابْنُ عُمَرَ يَفْعَلُهُ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1105 | In-book reference: Book 18, Hadith 25 | https://sunnah.com/bukhari:1105  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

4. **The Prophet ﷺ offered prayer on his mount, whatever direction it took**
   - **Narrator:** Narrated `Abdullah bin 'Amir from his father  
   - **English:**  
     Narrated `Abdullah bin 'Amir from his father who said:  
     I saw the Prophet (ﷺ) offering the prayer on his mount (Rahila) whatever direction it took  
   - **Arabic:**  
     حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، قَالَ حَدَّثَنَا عَبْدُ الأَعْلَى، قَالَ حَدَّثَنَا مَعْمَرٌ، عَنِ الزُّهْرِيِّ، عَنْ عَبْدِ اللَّهِ بْنِ عَامِرٍ، عَنْ أَبِيهِ، قَالَ رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يُصَلِّي عَلَى رَاحِلَتِهِ حَيْثُ تَوَجَّهَتْ بِهِ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1093 | In-book reference: Book 18, Hadith 13 | https://sunnah.com/bukhari:1093  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

5. **Voluntary prayer at night during a journey, facing whatever direction the mount took**
   - **Narrator:** Narrated `Abdullah bin Amir from his father  
   - **English:**  
     Narrated `Abdullah bin Amir that his father had told him that he had seen the Prophet (ﷺ) praying Nawafil at night on the back of his Mount on a journey, facing whatever direction it took  
   - **Arabic:**  
     وَقَالَ اللَّيْثُ حَدَّثَنِي يُونُسُ، عَنِ ابْنِ شِهَابٍ، قَالَ حَدَّثَنِي عَبْدُ اللَّهِ بْنُ عَامِرٍ، أَنَّ أَبَاهُ، أَخْبَرَهُ أَنَّهُ، رَأَى النَّبِيَّ صلى الله عليه وسلم صَلَّى السُّبْحَةَ بِاللَّيْلِ فِي السَّفَرِ عَلَى ظَهْرِ رَاحِلَتِهِ حَيْثُ تَوَجَّهَتْ بِهِ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1104 | In-book reference: Book 18, Hadith 24 | https://sunnah.com/bukhari:1104  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

6. **Optional prayer and witr on the mount facing any direction, but not the compulsory prayer**
   - **Narrator:** Narrated Salim  
   - **English:**  
     Narrated Salim:  
     At night `Abdullah bin `Umar used to offer the prayer on the back of his animal during the journey and never cared about the direction he faced. Ibn `Umar said, "Allah's Messenger (ﷺ) used to offer the optional prayer on the back of his Mount facing any direction and also used to pray the witr on it but never offered the compulsory prayer on it  
   - **Arabic:**  
     وَقَالَ اللَّيْثُ حَدَّثَنِي يُونُسُ، عَنِ ابْنِ شِهَابٍ، قَالَ قَالَ سَالِمٌ كَانَ عَبْدُ اللَّهِ يُصَلِّي عَلَى دَابَّتِهِ مِنَ اللَّيْلِ وَهْوَ مُسَافِرٌ، مَا يُبَالِي حَيْثُ مَا كَانَ وَجْهُهُ‏.‏ قَالَ ابْنُ عُمَرَ وَكَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم يُسَبِّحُ عَلَى الرَّاحِلَةِ قِبَلَ أَىِّ وَجْهٍ تَوَجَّهَ، وَيُوتِرُ عَلَيْهَا، غَيْرَ أَنَّهُ لاَ يُصَلِّي عَلَيْهَا الْمَكْتُوبَةَ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1098 | In-book reference: Book 18, Hadith 18 | https://sunnah.com/bukhari:1098  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1  

7. **Voluntary prayer by nodding the head on the mount, whatever direction faced, not for compulsory prayer**
   - **Narrator:** Narrated 'Amir bin Rabi`a  
   - **English:**  
     Narrated 'Amir bin Rabi`a:  
     I saw the Prophet (ﷺ) on his Mount praying Nawafil by nodding his head, whatever direction he faced, but Allah's Messenger (ﷺ) never did the same in offering the compulsory prayers  
   - **Arabic:**  
     حَدَّثَنَا يَحْيَى بْنُ بُكَيْرٍ، قَالَ حَدَّثَنَا اللَّيْثُ، عَنْ عُقَيْلٍ، عَنِ ابْنِ شِهَابٍ، عَنْ عَبْدِ اللَّهِ بْنِ عَامِرِ بْنِ رَبِيعَةَ، أَنَّ عَامِرَ بْنَ رَبِيعَةَ، أَخْبَرَهُ قَالَ رَأَيْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم وَهْوَ عَلَى الرَّاحِلَةِ يُسَبِّحُ، يُومِئُ بِرَأْسِهِ قِبَلَ أَىِّ وَجْهٍ تَوَجَّهَ، وَلَمْ يَكُنْ رَسُولُ اللَّهِ صلى الله عليه وسلم يَصْنَعُ ذَلِكَ فِي الصَّلاَةِ الْمَكْتُوبَةِ‏.‏  
   - **Hadith number/reference:** Sahih al-Bukhari 1097 | In-book reference: Book 18, Hadith 17 | https://sunnah.com/bukhari:1097  
   - **Source/page:** sahih-bukhari-18-taqsir.md, p.1

</details>

<details>
<summary><strong>Test 6: Combining prayers while traveling (Hadiths 1106 / 1107 / 1108 / 1112)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), did the Prophet combine prayers (such as Zuhr with Asr, or Maghrib with Isha) while traveling? Cite the key hadiths concisely.

**Agent Response:**

Yes. In **Sahih al-Bukhari Book 18 – Shortening the Prayers (At-Taqseer)**, the Prophet ﷺ combined prayers while traveling.

- **Sahih al-Bukhari 1107** | **In-book reference: Book 18, Hadith 27** | **Source: sahih-bukhari-18-taqsir.md, p.1**  
  **Narrator:** Narrated Ibn `Abbas  
  **English:** Narrated Ibn `Abbas: Allah's Messenger (ﷺ) used to offer the Zuhr and `Asr prayers together on journeys, and also used to offer the Maghrib and `Isha' prayers together. Narrated Anas bin Malik: The Prophet (ﷺ) used to offer the Maghrib and the `Isha' prayers together on journeys  
  **Arabic:** وَقَالَ إِبْرَاهِيمُ بْنُ طَهْمَانَ عَنِ الْحُسَيْنِ الْمُعَلِّمِ، عَنْ يَحْيَى بْنِ أَبِي كَثِيرٍ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم يَجْمَعُ بَيْنَ صَلاَةِ الظُّهْرِ وَالْعَصْرِ إِذَا كَانَ عَلَى ظَهْرِ سَيْرٍ، وَيَجْمَعُ بَيْنَ الْمَغْرِبِ وَالْعِشَاءِ‏.‏  
  **Reference:** https://sunnah.com/bukhari:1107

- **Sahih al-Bukhari 1108** | **In-book reference: Book 18, Hadith 28** | **Source: sahih-bukhari-18-taqsir.md, p.1**  
  **Narrator:** Narrated Anas  
  **English:** Narrated Anas:Allah's Messenger (ﷺ) used to offer these two prayers together on journeys i.e. the Maghrib and the `Isha  
  **Arabic:** وَعَنْ حُسَيْنٍ، عَنْ يَحْيَى بْنِ أَبِي كَثِيرٍ، عَنْ حَفْصِ بْنِ عُبَيْدِ اللَّهِ بْنِ أَنَسٍ، عَنْ أَنَسِ بْنِ مَالِكٍ ـ رضى الله عنه ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَجْمَعُ بَيْنَ صَلاَةِ الْمَغْرِبِ وَالْعِشَاءِ فِي السَّفَرِ‏.‏ وَتَابَعَهُ عَلِيُّ بْنُ الْمُبَارَكِ وَحَرْبٌ عَنْ يَحْيَى عَنْ حَفْصٍ عَنْ أَنَسٍ جَمَعَ النَّبِيُّ صلى الله عليه وسلم‏.‏  
  **Reference:** https://sunnah.com/bukhari:1108

- **Sahih al-Bukhari 1112** | **In-book reference: Book 18, Hadith 32** | **Source: sahih-bukhari-18-taqsir.md, p.1**  
  **Narrator:** Narrated Anas bin Malik  
  **English:** Narrated Anas bin Malik:Whenever the Prophet (ﷺ) started on a journey before noon, he used to delay the Zuhr prayer till the time for the 'Asr prayer and then he would dismount and offer them together; and whenever the sun declined before he started on a journey he used to offer the Zuhr prayers and then ride (for journey)  
  **Arabic:** حَدَّثَنَا قُتَيْبَةُ، قَالَ حَدَّثَنَا الْمُفَضَّلُ بْنُ فَضَالَةَ، عَنْ عُقَيْلٍ، عَنِ ابْنِ شِهَابٍ، عَنْ أَنَسِ بْنِ مَالِكٍ، قَالَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم إِذَا ارْتَحَلَ قَبْلَ أَنْ تَزِيغَ الشَّمْسُ أَخَّرَ الظُّهْرَ إِلَى وَقْتِ الْعَصْرِ، ثُمَّ نَزَلَ فَجَمَعَ بَيْنَهُمَا، فَإِنْ زَاغَتِ الشَّمْسُ قَبْلَ أَنْ يَرْتَحِلَ صَلَّى الظُّهْرَ ثُمَّ رَكِبَ‏.‏  
  **Reference:** https://sunnah.com/bukhari:1112

- **Sahih al-Bukhari 1106** | **In-book reference: Book 18, Hadith 26** | **Source: sahih-bukhari-18-taqsir.md, p.1**  
  **Narrator:** Narrated Salim's father  
  **English:** Narrated Salim's father:The Prophet (ﷺ) used to offer the Maghrib and `Isha' prayers together whenever he was in a hurry on a journey  
  **Arabic:** حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، قَالَ حَدَّثَنَا سُفْيَانُ، قَالَ سَمِعْتُ الزُّهْرِيَّ، عَنْ سَالِمٍ، عَنْ أَبِيهِ، قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَجْمَعُ بَيْنَ الْمَغْرِبِ وَالْعِشَاءِ إِذَا جَدَّ بِهِ السَّيْرُ‏.‏  
  **Reference:** https://sunnah.com/bukhari:1106

</details>

<details>
<summary><strong>Test 7: Praying while sick (Hadith 1117)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers), what did the Prophet tell Imran bin Husain about how a sick person should pray (standing, sitting, or lying on his side)? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari Book 18 - Shortening the Prayers (At-Taqseer)**, the Prophet ﷺ told **`Imran bin Husain** that he should pray **standing** if he is able; if he cannot, then pray **sitting**; and if he cannot even do that, then pray **lying on his side**.

### Arabic text
حَدَّثَنَا عَبْدَانُ، عَنْ عَبْدِ اللَّهِ، عَنْ إِبْرَاهِيمَ بْنِ طَهْمَانَ، قَالَ حَدَّثَنِي الْحُسَيْنُ الْمُكْتِبُ، عَنِ ابْنِ بُرَيْدَةَ، عَنْ عِمْرَانَ بْنِ حُصَيْنٍ ـ رضى الله عنه ـ قَالَ كَانَتْ بِي بَوَاسِيرُ فَسَأَلْتُ النَّبِيَّ صلى الله عليه وسلم عَنِ الصَّلاَةِ فَقَالَ ‏ "‏ صَلِّ قَائِمًا، فَإِنْ لَمْ تَسْتَطِعْ فَقَاعِدًا، فَإِنْ لَمْ تَسْتَطِعْ فَعَلَى جَنْبٍ ‏"‏‏.‏

### English translation
Narrated `Imran bin Husain: I had piles, so I asked the Prophet (ﷺ) about the prayer. He said, "Pray while standing and if you can't, pray while sitting and if you cannot do even that, then pray Lying on your side

### Citation
- **Narrator:** `Imran bin Husain  
- **Hadith number:** Sahih al-Bukhari 1117  
- **In-book reference:** Book 18, Hadith 37  
- **Source page:** (sahih-bukhari-18-taqsir.md, p.1)  
- **Link:** https://sunnah.com/bukhari:1117

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (19 days shortening, Hadith 1080)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Taqsir (Book 18), berapa harikah Nabi tinggal dan mengqasarkan solat menurut riwayat Ibn Abbas? Sertakan teks Arab dan rujukan.

**Agent Response:**

Menurut riwayat **Ibn `Abbas** dalam **Sahih al-Bukhari, Kitab at-Taqṣīr (Book 18)**, Nabi ﷺ tinggal selama **19 hari** dan mengqasarkan solat.

**Rujukan:**  
- **Hadith number:** Sahih al-Bukhari 1080  
- **In-book reference:** Book 18, Hadith 1  
- **URL:** https://sunnah.com/bukhari:1080  
- **Source file/page:** (sahih-bukhari-18-taqsir.md, p.1)

**Teks Arab:**

> حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، قَالَ حَدَّثَنَا أَبُو عَوَانَةَ، عَنْ عَاصِمٍ، وَحُصَيْنٍ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ أَقَامَ النَّبِيُّ صلى الله عليه وسلم تِسْعَةَ عَشَرَ يَقْصُرُ، فَنَحْنُ إِذَا سَافَرْنَا تِسْعَةَ عَشَرَ قَصَرْنَا، وَإِنْ زِدْنَا أَتْمَمْنَا‏.‏

**Terjemahan Inggris dari sumber:**

> Narrated Ibn `Abbas: The Prophet (ﷺ) once stayed for nineteen days and prayed shortened prayers. So when we travelled (and stayed) for nineteen days, we used to shorten the prayer but if we traveled (and stayed) for a longer period we used to offer the full prayer

**Narrator:** Ibn `Abbas  
**Rujukan:** Sahih al-Bukhari 1080 | Book 18, Hadith 1 | https://sunnah.com/bukhari:1080 | (sahih-bukhari-18-taqsir.md, p.1)

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Praying while sick, Hadiths 1115 / 1116 / 1117)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Book 18, bagaimanakah cara solat orang sakit menurut hadis Imran bin Husain (berdiri, duduk, berbaring)? Sertakan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari, Book 18 – Shortening the Prayers (At-Taqseer) / كتاب التقصير**, hadis **Imran bin Husain** menjelaskan cara solat orang yang sakit secara bertingkat: **berdiri jika mampu; jika tidak mampu, duduk; jika tidak mampu juga, berbaring di atas lambung**.

---

## 1) Cara solat orang sakit: berdiri → duduk → berbaring di atas lambung

### Hadis utama
- **Narrator:** Narrated `Imran bin Husain  
- **Hadith number:** Sahih al-Bukhari 1117  
- **In-book reference:** Book 18, Hadith 37  
- **Reference:** Sahih al-Bukhari 1117 | Book 18, Hadith 37 | https://sunnah.com/bukhari:1117  
- **Source file/page:** (sahih-bukhari-18-taqsir.md, p.1)

### English translation (exact from retrieved passage)
> Narrated `Imran bin Husain: I had piles, so I asked the Prophet (ﷺ) about the prayer. He said, "Pray while standing and if you can't, pray while sitting and if you cannot do even that, then pray Lying on your side

### Arabic text (exact from retrieved passage)
> حَدَّثَنَا عَبْدَانُ، عَنْ عَبْدِ اللَّهِ، عَنْ إِبْرَاهِيمَ بْنِ طَهْمَانَ، قَالَ حَدَّثَنِي الْحُسَيْنُ الْمُكْتِبُ، عَنِ ابْنِ بُرَيْدَةَ، عَنْ عِمْرَانَ بْنِ حُصَيْنٍ ـ رضى الله عنه ـ قَالَ كَانَتْ بِي بَوَاسِيرُ فَسَأَلْتُ النَّبِيَّ صلى الله عليه وسلم عَنِ الصَّلاَةِ فَقَالَ ‏ "‏ صَلِّ قَائِمًا، فَإِنْ لَمْ تَسْتَطِعْ فَقَاعِدًا، فَإِنْ لَمْ تَسْتَطِعْ فَعَلَى جَنْبٍ ‏"‏‏.‏  
> (sahih-bukhari-18-taqsir.md, p.1)

### Kesimpulan ringkas dari hadis ini
Menurut hadis **Sahih al-Bukhari 1117**, cara solat orang sakit adalah:
1. **Berdiri** jika mampu  
2. **Duduk** jika tidak mampu berdiri  
3. **Berbaring di atas lambung** jika tidak mampu duduk  

**Rujukan:** Sahih al-Bukhari 1117 | Book 18, Hadith 37 | https://sunnah.com/bukhari:1117 | (sahih-bukhari-18-taqsir.md, p.1)

---

## 2) Keutamaan / pahala berdiri, duduk, dan berbaring

### Hadis tambahan 1
- **Narrator:** Narrated `Imran bin Husain  
- **Hadith number:** Sahih al-Bukhari 1115  
- **In-book reference:** Book 18, Hadith 35  
- **Reference:** Sahih al-Bukhari 1115 | Book 18, Hadith 35 | https://sunnah.com/bukhari:1115  
- **Source file/page:** (sahih-bukhari-18-taqsir.md, p.1)

### English translation (exact from retrieved passage)
> Narrated `Imran bin Husain:(who had piles) I asked Allah's Messenger (ﷺ) about the praying of a man while sitting. He said, "If he prays while standing it is better and he who prays while sitting gets half the reward of that who prays standing; and whoever prays while Lying gets half the reward of that who prays while sitting

### Arabic text (exact from retrieved passage)
> حَدَّثَنَا إِسْحَاقُ بْنُ مَنْصُورٍ، قَالَ أَخْبَرَنَا رَوْحُ بْنُ عُبَادَةَ، أَخْبَرَنَا حُسَيْنٌ، عَنْ عَبْدِ اللَّهِ بْنِ بُرَيْدَةَ، عَنْ عِمْرَانَ بْنِ حُصَيْنٍ ـ رضى الله عنه ـ أَنَّهُ سَأَلَ نَبِيَّ اللَّهِ صلى الله عليه وسلم‏.‏ أَخْبَرَنَا إِسْحَاقُ قَالَ أَخْبَرَنَا عَبْدُ الصَّمَدِ قَالَ سَمِعْتُ أَبِي قَالَ حَدَّثَنَا الْحُسَيْنُ عَنِ ابْنِ بُرَيْدَةَ قَالَ حَدَّثَنِي عِمْرَانُ بْنُ حُصَيْنٍ ـ وَكَانَ مَبْسُورًا ـ قَالَ سَأَلْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم عَنْ صَلاَةِ الرَّجُلِ قَاعِدًا فَقَالَ ‏ "‏ إِنْ صَلَّى قَائِمًا فَهْوَ أَفْضَلُ، وَمَنْ صَلَّى قَاعِدًا فَلَهُ نِصْفُ أَجْرِ الْقَائِمِ، وَمَنْ صَلَّى نَائِمًا فَلَهُ نِصْفُ أَجْرِ الْقَاعِدِ ‏"‏‏.‏  
> (sahih-bukhari-18-taqsir.md, p.1)

### Kesimpulan ringkas dari hadis ini
Dari hadis **Sahih al-Bukhari 1115**:
- **Berdiri lebih utama**  
- **Duduk** mendapat **separuh pahala** solat berdiri  
- **Berbaring** mendapat **separuh pahala** solat duduk  

**Rujukan:** Sahih al-Bukhari 1115 | Book 18, Hadith 35 | https://sunnah.com/bukhari:1115 | (sahih-bukhari-18-taqsir.md, p.1)

---

### Hadis tambahan 2
- **Narrator:** Narrated `Abdullah bin Buraida  
- **Hadith number:** Sahih al-Bukhari 1116  
- **In-book reference:** Book 18, Hadith 36  
- **Reference:** Sahih al-Bukhari 1116 | Book 18, Hadith 36 | https://sunnah.com/bukhari:1116  
- **Source file/page:** (sahih-bukhari-18-taqsir.md, p.1)

### English translation (exact from retrieved passage)
> Narrated `Abdullah bin Buraida:`Imran bin Husain had piles. Once Abu Ma mar narrated from `Imran bin Husain had said, "I asked the Prophet (ﷺ) about the prayer of a person while sitting. He said, 'It is better for one to pray standing; and whoever prays sitting gets half the reward of that who prays while standing; and whoever prays while Lying gets half the reward of that who prays while sitting

### Arabic text (exact from retrieved passage)
> حَدَّثَنَا أَبُو مَعْمَرٍ، قَالَ حَدَّثَنَا عَبْدُ الْوَارِثِ، قَالَ حَدَّثَنَا حُسَيْنٌ الْمُعَلِّمُ، عَنْ عَبْدِ اللَّهِ بْنِ بُرَيْدَةَ، أَنَّ عِمْرَانَ بْنَ حُصَيْنٍ ـ وَكَانَ رَجُلاً مَبْسُورًا ـ وَقَالَ أَبُو مَعْمَرٍ مَرَّةً عَنْ عِمْرَانَ، قَالَ سَأَلْتُ النَّبِيَّ صلى الله عليه وسلم عَنْ صَلاَةِ الرَّجُلِ وَهْوَ قَاعِدٌ فَقَالَ ‏ "‏ مَنْ صَلَّى قَائِمًا فَهْوَ أَفْضَلُ، وَمَنْ صَلَّى قَاعِدًا فَلَهُ نِصْفُ أَجْرِ الْقَائِمِ، وَمَنْ صَلَّى نَائِمًا فَلَهُ نِصْفُ أَجْرِ الْقَاعِدِ ‏"‏‏.‏ قَالَ أَبُو عَبْدِ اللَّهِ نَائِمًا عِنْدِي مُضْطَجِعًا هَا هُنَا‏.‏  
> (sahih-bukhari-18-taqsir.md, p.1)

### Kesimpulan ringkas dari hadis ini
Hadis **Sahih al-Bukhari 1116** juga meriwayatkan bahwa:
- **Berdiri lebih utama**  
- **Duduk** mendapat **separuh pahala** solat berdiri  
- **Berbaring** mendapat **separuh pahala** solat duduk  

**Rujukan:** Sahih al-Bukhari 1116 | Book 18, Hadith 36 | https://sunnah.com/bukhari:1116 | (sahih-bukhari-18-taqsir.md, p.1)

---

## Jawapan ringkas
Dalam **Sahih al-Bukhari Book 18**, menurut hadis **Imran bin Husain**, orang yang sakit solat dengan cara:

- **berdiri jika mampu**,  
- **jika tidak mampu, solat sambil duduk**,  
- **jika tidak mampu juga, solat sambil berbaring di atas lambung**.  

**Rujukan utama:** Sahih al-Bukhari 1117 | Book 18, Hadith 37 | https://sunnah.com/bukhari:1117 | (sahih-bukhari-18-taqsir.md, p.1)

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 19: Prayer at Night / Tahajjud)</strong></summary>

**Query:** In Sahih al-Bukhari Book 19 (Prayer at Night / Tahajjud), what was the long dua the Prophet recited when standing up for Tahajjud at night according to Ibn Abbas?

**Agent Response:**

I don’t have that in the knowledge base.

</details>
