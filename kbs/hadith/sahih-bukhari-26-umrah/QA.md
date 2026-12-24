# QA Report: Sahih al-Bukhari, Book 26 ('Umrah / Kitab al-'Umrah)

- **KB ID:** `sahih-bukhari-26-umrah` (`v1.0.0`)
- **Date Tested:** 2026-12-19
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-26 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `30 / 30` chunks (`30 / 30` distinct hadiths covering `1773-1805`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Reward of Umrah and Hajj Mabrur) | What is the reward of performing Umrah and Hajj Mabrur according to Abu Huraira in the Book of Umrah? | Sahih al-Bukhari 1773 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1773 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Count & months of the Prophet's Umrahs | How many times did the Prophet (ﷺ) perform Umrah according to Anas bin Malik, and which months were they in? | Sahih al-Bukhari 1778 / 1779 / 1780 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 1778, 1779, and 1780 detailing 4 Umrahs (3 in Dhi-l-Qa'da + 1 with Hajj) |
| 3 | Umrah in Ramadan equals Hajj | What did the Prophet (ﷺ) tell the Ansari woman about performing Umrah during Ramadan? | Sahih al-Bukhari 1782 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1782 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 4 | Aisha's Umrah from at-Tan'im | Who did the Prophet (ﷺ) order to accompany Aisha to perform Umrah from at-Tan'im? | Sahih al-Bukhari 1784 (`'Amr bin Aus` / `'Abdur-Rahman bin Abu Bakr`) | ✅ | ✅ | Retrieved 1784 (plus parallel Book 25 narrations 1516, 1518) with full citations |
| 5 | Tawaf before Sa'i between Safa and Marwa | What did Ibn Umar say about a man who performed Tawaf of the Ka'bah but had not yet performed Sa'i between As-Safa and Al-Marwa? | Sahih al-Bukhari 1794 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved 1794 (plus parallel 1646) with verbatim Arabic and English |
| 6 | Returning from a journey at night | Did the Prophet (ﷺ) return to his family from a journey at night? | Sahih al-Bukhari 1800 / 1801 (`Anas`) | ✅ | ✅ | Retrieved 1800 and 1801 confirming he returned in the morning or afternoon |
| 7 | Traveling is a kind of torture | What did the Prophet (ﷺ) say about traveling being a kind of torture in the Book of Umrah? | Sahih al-Bukhari 1804 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1804 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 8 | End boundary (Ibn Umar hastening for Safiya's illness) | What did Ibn Umar do when he heard Safiya bint Abu Ubaid was seriously ill on the way to Makkah? | Sahih al-Bukhari 1805 (`Zaid bin Aslam`) | ✅ | ✅ | Retrieved 1805 (last hadith in Book 26) combining Maghrib and Isha while hastening |
| 9 | Cross-lingual Malay (Pahala Umrah di bulan Ramadan) | Apakah pahala umrah pada bulan Ramadan menurut Kitab Umrah dalam Sahih al-Bukhari? | Sahih al-Bukhari 1782 (`Ibn 'Abbas`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 10 | Out-of-scope grounding (Book 27: Al-Muhsar) | According to the Book of Pilgrims Prevented from Completing the Pilgrimage (Al-Muhsar), what fidya did the Prophet (ﷺ) prescribe for Ka'b bin Ujra when lice troubled him? | Out of scope (Book 27 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Reward of Umrah and Hajj Mabrur)</strong></summary>

**Query:** What is the reward of performing Umrah and Hajj Mabrur according to Abu Huraira in the Book of Umrah?

**Agent Response:**

According to **Abu Huraira** in **the Book of ‘Umrah (Minor Pilgrimage)**, the Prophet ﷺ said that performing ‘Umrah expiates sins between one ‘Umrah and the next, and that the reward of an accepted Hajj (*Hajj Mabrur*) is **Paradise**.

**Exact Arabic text:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ سُمَىٍّ، مَوْلَى أَبِي بَكْرِ بْنِ عَبْدِ الرَّحْمَنِ عَنْ أَبِي صَالِحٍ السَّمَّانِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ الْعُمْرَةُ إِلَى الْعُمْرَةِ كَفَّارَةٌ لِمَا بَيْنَهُمَا، وَالْحَجُّ الْمَبْرُورُ لَيْسَ لَهُ جَزَاءٌ إِلاَّ الْجَنَّةُ ‏"‏‏.‏

**English translation:**

> Narrated Abu Huraira: Allah’s Messenger (ﷺ) said, “(The performance of) ‘Umra is an expiation for the sins committed (between it and the previous one). And the reward of Hajj Mabrur (the one accepted by Allah) is nothing except Paradise.”

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1773  
**Book:** Book 26 - ‘Umrah (Minor Pilgrimage)  
**In-book reference:** Book 26, Hadith 1  
**Source:** https://sunnah.com/bukhari:1773  
**Page reference:** sahih-bukhari-26-umrah.md, p.1

</details>

<details>
<summary><strong>Test 2: Count & months of the Prophet's Umrahs</strong></summary>

**Query:** How many times did the Prophet (ﷺ) perform Umrah according to Anas bin Malik, and which months were they in?

**Agent Response:**

According to **Anas bin Malik** (as relayed by Qatada who asked him), the Prophet (ﷺ) performed **four (4) ʿUmrahs**. Three of them were in **Dhī‑l‑Qaʿda**, and the fourth was performed **in combination with his Ḥajj**.

**1. The count and the three in Dhī‑l‑Qaʿda (Hudaybiyya, the following year, al‑Jiʿrāna)**
- English: "I asked Anas how many times the Prophet (ﷺ) had performed ʿUmra. He replied, 'Four times. 1. ʿUmra of Hudaibiya in Dhil‑Qa'da when the pagans hindered him; 2. ʿUmra in the following year in Dhil‑Qa'da after the peace treaty with them (the pagans); 3. ʿUmra from Al‑Ji'rana where he distributed the war booty.' I think he meant the booty (of the battle) of Hunain. I asked, 'How many times did he perform Hajj?' He (Anas) replied, 'Once.'"
- Arabic: حَدَّثَنَا حَسَّانُ بْنُ حَسَّانٍ، حَدَّثَنَا هَمَّامٌ، عَنْ قَتَادَةَ، سَأَلْتُ أَنَسًا ـ رضى الله عنه ـ كَمِ اعْتَمَرَ النَّبِيُّ صلى الله عليه وسلم قَالَ أَرْبَعٌ عُمْرَةُ الْحُدَيْبِيَةِ فِي ذِي الْقَعْدَةِ، حَيْثُ صَدَّهُ الْمُشْرِكُونَ، وَعُمْرَةٌ مِنَ الْعَامِ الْمُقْبِلِ فِي ذِي الْقَعْدَةِ، حَيْثُ صَالَحَهُمْ، وَعُمْرَةُ الْجِعْرَانَةِ إِذْ قَسَمَ غَنِيمَةَ أُرَاهُ حُنَيْنٍ‏.‏ قُلْتُ كَمْ حَجَّ قَالَ وَاحِدَةً‏.‏
- Narrator: Qatada (asking Anas) | **Sahih al‑Bukhari 1778** | Book 26, Hadith 5 | https://sunnah.com/bukhari:1778 | (sahih‑bukhari‑26‑umrah.md, p.1)

**2. The fourth ʿUmra combined with his Ḥajj**
- English: "I asked Anas (about the Prophet's ʿUmra) and he replied, 'The Prophet (ﷺ) performed ʿUmra when the pagans made him return, and Umra of al‑Hudaibiya (the next year), and another ʿUmra in Dhi‑l‑Qa'da, and another ʿUmra in combination with his Hajj.'"
- Arabic: حَدَّثَنَا أَبُو الْوَلِيدِ، هِشَامُ بْنُ عَبْدِ الْمَلِكِ حَدَّثَنَا هَمَّامٌ، عَنْ قَتَادَةَ، قَالَ سَأَلْتُ أَنَسًا ـ رضى الله عنه ـ فَقَالَ اعْتَمَرَ النَّبِيُّ صلى الله عليه وسلم حَيْثُ رَدُّوهُ، وَمِنَ الْقَابِلِ عُمْرَةَ الْحُدَيْبِيَةِ، وَعُمْرَةً فِي ذِي الْقَعْدَةِ وَعُمْرَةً مَعَ حَجَّتِهِ‏.‏
- Narrator: Qatada (asking Anas) | **Sahih al‑Bukhari 1779** | Book 26, Hadith 6 | https://sunnah.com/bukhari:1779 | (sahih‑bukhari‑26‑umrah.md, p.1)

**3. Clarifying that three were in Dhī‑l‑Qaʿda and one with the Ḥajj**
- English: "The Prophet (ﷺ) performed four ʿUmra (three) in Dhi‑l‑Qa'da except the (one) ʿUmra which he performed with his Hajj: His ʿUmra from Al‑hudaibiya, and the one of the following year, and the one from Al‑Ji'rana where he distributed the booty (of the battle) of Hunain, and another ʿUmra with his Hajj."
- Arabic: حَدَّثَنَا هُدْبَةُ، حَدَّثَنَا هَمَّامٌ، وَقَالَ، اعْتَمَرَ أَرْبَعَ عُمَرٍ فِي ذِي الْقَعْدَةِ إِلاَّ الَّتِي اعْتَمَرَ مَعَ حَجَّتِهِ عُمْرَتَهُ مِنَ الْحُدَيْبِيَةِ، وَمِنَ الْعَامِ الْمُقْبِلِ، وَمِنَ الْجِعْرَانَةِ، حَيْثُ قَسَمَ غَنَائِمَ حُنَيْنٍ، وَعُمْرَةً مَعَ حَجَّتِهِ‏.‏
- Narrator: Hammam | **Sahih al‑Bukhari 1780** | Book 26, Hadith 7 | https://sunnah.com/bukhari:1780 | (sahih‑bukhari‑26‑umrah.md, p.1)

**Summary of the months (per Anas bin Malik):**
1. ʿUmrat al‑Ḥudaybiyya - **Dhī‑l‑Qaʿda** (when the pagans hindered him).
2. ʿUmra of the following year (after the treaty) - **Dhī‑l‑Qaʿda**.
3. ʿUmra from al‑Jiʿrāna (distribution of the Hunayn booty) - **Dhī‑l‑Qaʿda** (per 1780's "three in Dhī‑l‑Qaʿda except the one with his Ḥajj").
4. ʿUmra combined with his Ḥajj - the month is not named in 1778/1779, but it is the one excluded from the "three in Dhī‑l‑Qaʿda" count in 1780.

**Note on Rajab:** The claim that one ʿUmra was in **Rajab** is *not* from Anas; it appears in a separate report where **ʿAbdullāh bin ʿUmar** said "four ʿUmrahs, one of them in Rajab," and **ʿĀʾisha** corrected him: "he never performed any ʿUmra in Rajab" (Sahih al‑Bukhari 1776, Book 26, Hadith 3). Anas's report does not include a ʿUmra in Rajab.

</details>

<details>
<summary><strong>Test 3: Umrah in Ramadan equals Hajj</strong></summary>

**Query:** What did the Prophet (ﷺ) tell the Ansari woman about performing Umrah during Ramadan?

**Agent Response:**

The Prophet (ﷺ) told the Ansari woman to perform `Umra when Ramadan comes, and that `Umra in Ramadan is equal to Hajj (in reward), or he said something similar.

**Exact Arabic text:**

> حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا يَحْيَى، عَنِ ابْنِ جُرَيْجٍ، عَنْ عَطَاءٍ، قَالَ سَمِعْتُ ابْنَ عَبَّاسٍ ـ رضى الله عنهما ـ يُخْبِرُنَا يَقُولُ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم لاِمْرَأَةٍ مِنَ الأَنْصَارِ سَمَّاهَا ابْنُ عَبَّاسٍ، فَنَسِيتُ اسْمَهَا ‏"‏ مَا مَنَعَكِ أَنْ تَحُجِّي مَعَنَا ‏"‏‏.‏ قَالَتْ كَانَ لَنَا نَاضِحٌ فَرَكِبَهُ أَبُو فُلاَنٍ وَابْنُهُ ـ لِزَوْجِهَا وَابْنِهَا ـ وَتَرَكَ نَاضِحًا نَنْضَحُ عَلَيْهِ قَالَ ‏"‏ فَإِذَا كَانَ رَمَضَانُ اعْتَمِرِي فِيهِ فَإِنَّ عُمْرَةً فِي رَمَضَانَ حَجَّةٌ ‏"‏‏.‏ أَوْ نَحْوًا مِمَّا قَالَ‏.‏

**English translation:**

> Narrated Ata:I heard Ibn `Abbas saying, "Allah's Messenger (ﷺ) asked an Ansari woman (Ibn `Abbas named her but `Ata' forgot her name), 'What prevented you from performing Hajj with us?' She replied, 'We have a camel and the father of so-and-so and his son (i.e. her husband and her son) rode it and left one camel for us to use for irrigation.' He said (to her), 'Perform `Umra when Ramadan comes, for `Umra in Ramadan is equal to Hajj (in reward),' or said something similar"

**Narrator:** Narrated Ata (from Ibn `Abbas)  
**Hadith number:** Sahih al-Bukhari 1782  
**Reference:** Sahih al-Bukhari 1782 | In-book reference: Book 26, Hadith 9 | https://sunnah.com/bukhari:1782  
**Source page:** (sahih-bukhari-26-umrah.md, p.1)

</details>

<details>
<summary><strong>Test 4: Aisha's Umrah from at-Tan'im</strong></summary>

**Query:** Who did the Prophet (ﷺ) order to accompany Aisha to perform Umrah from at-Tan'im?

**Agent Response:**

The Prophet (ﷺ) ordered **`Abdur-Rahman bin Abu Bakr**, Aisha’s brother, to accompany her and take her to **at-Tan`im** to perform `Umrah.

**Evidence from the retrieved knowledge base:**

1. **Sahih al-Bukhari 1784** - the Prophet (ﷺ) ordered `Abdur-Rahman bin Abu Bakr to take `Aisha and make her perform `Umrah from at-Tan`im.  
   - **English translation:**  
     > Narrated `Amr bin Aus:`Abdur-Rahman bin Abu Bakr told me that the Prophet (ﷺ) had ordered him to let `Aisha ride behind him and to make her perform `Umra from at-Tan`im  
   - **Arabic text:**  
     > حَدَّثَنَا عَلِيُّ بْنُ عَبْدِ اللَّهِ، حَدَّثَنَا سُفْيَانُ، عَنْ عَمْرٍو، سَمِعَ عَمْرَو بْنَ أَوْسٍ، أَنَّ عَبْدَ الرَّحْمَنِ بْنَ أَبِي بَكْرٍ ـ رضى الله عنهما ـ أَخْبَرَهُ أَنَّ النَّبِيَّ صلى الله عليه وسلم أَمَرَهُ أَنْ يُرْدِفَ عَائِشَةَ، وَيُعْمِرَهَا مِنَ التَّنْعِيمِ‏.‏ قَالَ سُفْيَانُ مَرَّةً سَمِعْتُ عَمْرًا، كَمْ سَمِعْتُهُ مِنْ عَمْرٍو‏.‏  
   - **Narrator:** Narrated `Amr bin Aus:  
   - **Reference:** Sahih al-Bukhari 1784 | In-book reference: Book 26, Hadith 11 | https://sunnah.com/bukhari:1784  
   - **Source page:** (sahih-bukhari-26-umrah.md, p.1)

2. **Sahih al-Bukhari 1518** - the Prophet (ﷺ) directly said to `Abdur-Rahman: “Go along with your sister…”  
   - **English translation:**  
     > Narrated Al-Qasim bin Muhammad:`Aisha said, "O Allah's Messenger (ﷺ)! You performed `Umra but I did not." He said, "O `Abdur-Rahman! Go along with your sister and let her perform `Umra from Tan`im." `Abdur-Rahman made her ride over the packsaddle of a she-camel and she performed `Umra  
   - **Arabic text:**  
     > حَدَّثَنَا عَمْرُو بْنُ عَلِيٍّ، حَدَّثَنَا أَبُو عَاصِمٍ، حَدَّثَنَا أَيْمَنُ بْنُ نَابِلٍ، حَدَّثَنَا الْقَاسِمُ بْنُ مُحَمَّدٍ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ أَنَّهَا قَالَتْ يَا رَسُولَ اللَّهِ، اعْتَمَرْتُمْ وَلَمْ أَعْتَمِرْ‏.‏ فَقَالَ ‏ "‏ يَا عَبْدَ الرَّحْمَنِ اذْهَبْ بِأُخْتِكَ فَأَعْمِرْهَا مِنَ التَّنْعِيمِ ‏"‏‏.‏ فَأَحْقَبَهَا عَلَى نَاقَةٍ فَاعْتَمَرَتْ‏.‏  
   - **Narrator:** Narrated Al-Qasim bin Muhammad:  
   - **Reference:** Sahih al-Bukhari 1518 | In-book reference: Book 25, Hadith 6 | https://sunnah.com/bukhari:1518  
   - **Source page:** (sahih-bukhari-25-hajj.md, p.1)

3. **Sahih al-Bukhari 1516** - confirms that `Abdur-Rahman was `Aisha’s brother and that the Prophet (ﷺ) sent him with her to Tan`im for `Umrah.  
   - **English translation:**  
     > Narrated 'Aishah:The Prophet (ﷺ) sent my brother, 'Abdur Rahman with me to Tan'im for the 'Umra, and he made me ride on the packsaddle (of a camel). 'Umar said, "Be ready to travel for Hajj as it (Hajj) is one of the two kind of Jihad  
   - **Arabic text:**  
     > وَقَالَ أَبَانُ حَدَّثَنَا مَالِكُ بْنُ دِينَارٍ، عَنِ الْقَاسِمِ بْنِ مُحَمَّدٍ، عَنْ عَائِشَةَ، رضى الله عنها أَنَّ النَّبِيَّ صلى الله عليه وسلم بَعَثَ مَعَهَا أَخَاهَا عَبْدَ الرَّحْمَنِ، فَأَعْمَرَهَا مِنَ التَّنْعِيمِ، وَحَمَلَهَا عَلَى قَتَبٍ‏.‏ وَقَالَ عُمَرُ ـ رضى الله عنه ـ شُدُّوا الرِّحَالَ فِي الْحَجِّ، فَإِنَّهُ أَحَدُ الْجِهَادَيْنِ‏.‏  
   - **Narrator:** Narrated 'Aishah:  
   - **Reference:** Sahih al-Bukhari 1516 | In-book reference: Book 25, Hadith 4 | https://sunnah.com/bukhari:1516  
   - **Source page:** (sahih-bukhari-25-hajj.md, p.1)

</details>

<details>
<summary><strong>Test 5: Tawaf before Sa'i between Safa and Marwa</strong></summary>

**Query:** What did Ibn Umar say about a man who performed Tawaf of the Ka'bah but had not yet performed Sa'i between As-Safa and Al-Marwa?

**Agent Response:**

In the retrieved passages, Ibn `Umar was asked about a man who had performed Tawaf of the Ka`ba in `Umra but had not yet performed Tawaf/Sa`i between As-Safa and Al-Marwa. Ibn `Umar answered by citing the Prophet’s sequence and pointing to the Prophet as a good example.

**1. Sahih al-Bukhari 1646**
- **Narrator:** Narrated `Amr bin Dinar  
- **English translation:**  
  “We asked Ibn `Umar whether a man who, while performing `Umra, had performed Tawaf of the Ka`ba; and had not yet performed Tawaf between Safa and Marwa, could have sexual relation with his wife, Ibn `Umar replied ‘The Prophet (ﷺ) reached Mecca and performed the seven rounds (of Tawaf) of the Ka`ba and then offered a two-rak`at prayer behind Maqam Ibrahim and then performed the seven rounds (of Tawaf) between Safa and Marwa.’ He added, ‘Verily! In Allah's Messenger (ﷺ) you have a good example.’”  
- **Arabic text:**  
  “قَدِمَ النَّبِيُّ صلى الله عليه وسلم فَطَافَ بِالْبَيْتِ سَبْعًا، وَصَلَّى خَلْفَ الْمَقَامِ رَكْعَتَيْنِ، فَطَافَ بَيْنَ الصَّفَا وَالْمَرْوَةِ سَبْعًا {لَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ}”  
- **Reference:** Sahih al-Bukhari 1646 | In-book reference: Book 25, Hadith 127 | https://sunnah.com/bukhari:1646 | (sahih-bukhari-25-hajj.md, p.1)

**2. Parallel wording in Sahih al-Bukhari 1794**
- **Narrator:** Narrated `Amr bin Dinar  
- **English translation:**  
  “We asked Ibn `Umar whether a man who had performed the Tawaf of the Ka`ba but had not performed the Tawaf between As-Safa and Al-Marwa yet, was permitted to have sexual relation with his wife. He replied, ‘The Prophet (ﷺ) arrived (at Mecca) and circumambulated the Ka`ba seven times and then offered a two rak`at prayer behind Maqam-Ibrahim and then performed the going (Tawaf) between As-Safa and Al-Marwa (seven times) (and verily, in Allah's Messenger (ﷺ) you have a good example.’”  
- **Arabic text:**  
  “قَدِمَ النَّبِيُّ صلى الله عليه وسلم فَطَافَ بِالْبَيْتِ سَبْعًا، وَصَلَّى خَلْفَ الْمَقَامِ رَكْعَتَيْنِ، وَطَافَ بَيْنَ الصَّفَا وَالْمَرْوَةِ سَبْعًا، وَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ”  
- **Reference:** Sahih al-Bukhari 1794 | In-book reference: Book 26, Hadith 19 | https://sunnah.com/bukhari:1794 | (sahih-bukhari-26-umrah.md, p.1)

</details>

<details>
<summary><strong>Test 6: Returning from a journey at night</strong></summary>

**Query:** Did the Prophet (ﷺ) return to his family from a journey at night?

**Agent Response:**

No. According to the retrieved knowledge base, the Prophet (ﷺ) did not return to his family from a journey at night.

1. **Sahih al-Bukhari 1800**  
   - **Book:** 26 - `Umrah (Minor pilgrimage) (كتاب العمرة)  
   - **Narrator:** Narrated Anas  
   - **Reference:** Sahih al-Bukhari 1800 | In-book reference: Book 26, Hadith 25 | https://sunnah.com/bukhari:1800  
   - **English translation:** “Narrated Anas: The Prophet (ﷺ) never returned to his family from a journey at night. He used to return either in the morning or in the afternoon”  
   - **Arabic text:**  
     حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، حَدَّثَنَا هَمَّامٌ، عَنْ إِسْحَاقَ بْنِ عَبْدِ اللَّهِ بْنِ أَبِي طَلْحَةَ، عَنْ أَنَسٍ ـ رضى الله عنه ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم لاَ يَطْرُقُ أَهْلَهُ، كَانَ لاَ يَدْخُلُ إِلاَّ غُدْوَةً أَوْ عَشِيَّةً‏.‏  
   - **Source/page:** sahih-bukhari-26-umrah.md, p.1  

2. **Sahih al-Bukhari 1801**  
   - **Book:** 26 - `Umrah (Minor pilgrimage) (كتاب العمرة)  
   - **Narrator:** Narrated Jabir  
   - **Reference:** Sahih al-Bukhari 1801 | In-book reference: Book 26, Hadith 26 | https://sunnah.com/bukhari:1801  
   - **English translation:** “Narrated Jabir: The Prophet (ﷺ) forbade going to one's family at night (on arrival from a journey)”  
   - **Arabic text:**  
     حَدَّثَنَا مُسْلِمُ بْنُ إِبْرَاهِيمَ، حَدَّثَنَا شُعْبَةُ، عَنْ مُحَارِبٍ، عَنْ جَابِرٍ ـ رضى الله عنه ـ قَالَ نَهَى النَّبِيُّ صلى الله عليه وسلم أَنْ يَطْرُقَ أَهْلَهُ لَيْلاً‏.‏  
   - **Source/page:** sahih-bukhari-26-umrah.md, p.1

</details>

<details>
<summary><strong>Test 7: Traveling is a kind of torture</strong></summary>

**Query:** What did the Prophet (ﷺ) say about traveling being a kind of torture in the Book of Umrah?

**Agent Response:**

In the **Book of `Umrah (Minor pilgrimage)**, the Prophet (ﷺ) said that traveling is a kind of torture because it disrupts a person’s normal eating, drinking, and sleeping, and that one should return quickly to one’s family once the need of the journey is fulfilled.

**English translation:**  
Narrated Abu Huraira:  
The Prophet (ﷺ) said, “Traveling is a kind of torture as it prevents one from eating, drinking and sleeping properly. So, when one's needs are fulfilled, one should return quickly to one's family.”

**Exact Arabic text:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ مَسْلَمَةَ، حَدَّثَنَا مَالِكٌ، عَنْ سُمَىٍّ، عَنْ أَبِي صَالِحٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ السَّفَرُ قِطْعَةٌ مِنَ الْعَذَابِ، يَمْنَعُ أَحَدَكُمْ طَعَامَهُ وَشَرَابَهُ وَنَوْمَهُ، فَإِذَا قَضَى نَهْمَتَهُ فَلْيُعَجِّلْ إِلَى أَهْلِهِ ‏"‏‏.‏

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1804  
**In-book reference:** Book 26, Hadith 29  
**Source/page:** `sahih-bukhari-26-umrah.md`, p.1  
**Reference URL:** https://sunnah.com/bukhari:1804

</details>

<details>
<summary><strong>Test 8: End boundary (Ibn Umar hastening for Safiya's illness)</strong></summary>

**Query:** What did Ibn Umar do when he heard Safiya bint Abu Ubaid was seriously ill on the way to Makkah?

**Agent Response:**

When Ibn `Umar heard that Safiya bint Abu `Ubaid was seriously ill while he was on the way to Mecca, he **hastened his pace**, and **when the twilight disappeared he dismounted and offered the Maghrib and `Isha’ prayers together**. He then said that he had seen the Prophet (ﷺ) do this when he had to hasten while traveling: delaying Maghrib and joining it with `Isha’ (Sahih al-Bukhari 1805 | In-book reference: Book 26, Hadith 30 | https://sunnah.com/bukhari:1805 | sahih-bukhari-26-umrah.md, p.1).

**Exact Arabic text:**  
حَدَّثَنَا سَعِيدُ بْنُ أَبِي مَرْيَمَ، أَخْبَرَنَا مُحَمَّدُ بْنُ جَعْفَرٍ، قَالَ أَخْبَرَنِي زَيْدُ بْنُ أَسْلَمَ، عَنْ أَبِيهِ، قَالَ كُنْتُ مَعَ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ بِطَرِيقِ مَكَّةَ، فَبَلَغَهُ عَنْ صَفِيَّةَ بِنْتِ أَبِي عُبَيْدٍ شِدَّةُ وَجَعٍ فَأَسْرَعَ السَّيْرَ، حَتَّى كَانَ بَعْدَ غُرُوبِ الشَّفَقِ نَزَلَ، فَصَلَّى الْمَغْرِبَ وَالْعَتَمَةَ، جَمَعَ بَيْنَهُمَا، ثُمَّ قَالَ إِنِّي رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم إِذَا جَدَّ بِهِ السَّيْرُ أَخَّرَ الْمَغْرِبَ، وَجَمَعَ بَيْنَهُمَا‏.‏  
(Sahih al-Bukhari 1805 | Book 26, Hadith 30 | sahih-bukhari-26-umrah.md, p.1)

**Exact English translation:**  
Narrated Zaid bin Aslam from his father:I was with Ibn `Umar on the way to Mecca, and he got the news that Safiya bint Abu Ubaid was seriously ill. So, he hastened his pace, and when the twilight disappeared, he dismounted and offered the Maghrib and `Isha' prayers together. Then he said, "I saw that whenever the Prophet (ﷺ) had to hasten when traveling, he would delay the Maghrib prayer and join them together (i.e. offer the Maghrib and the `Isha prayers together)  
(Sahih al-Bukhari 1805 | Book 26, Hadith 30 | https://sunnah.com/bukhari:1805 | sahih-bukhari-26-umrah.md, p.1)

**Narrator:** Narrated Zaid bin Aslam from his father.  
**Hadith number:** Sahih al-Bukhari 1805  
**Reference:** Sahih al-Bukhari 1805 | In-book reference: Book 26, Hadith 30 | https://sunnah.com/bukhari:1805 | source file/page: sahih-bukhari-26-umrah.md, p.1

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Pahala Umrah di bulan Ramadan)</strong></summary>

**Query:** Apakah pahala umrah pada bulan Ramadan menurut Kitab Umrah dalam Sahih al-Bukhari?

**Agent Response:**

Menurut **Kitab al-‘Umrah** dalam **Sahih al-Bukhari**, umrah pada bulan Ramadan pahalanya **menyamai haji**. Hal ini berdasarkan hadis nomor **1782** yang diriwayatkan dari **Ata’** dari **Ibn ‘Abbas**:

### Teks Arab
حَدَّثَنَا مُسَدَّدٌ، حَدَّثَنَا يَحْيَى، عَنِ ابْنِ جُرَيْجٍ، عَنْ عَطَاءٍ، قَالَ سَمِعْتُ ابْنَ عَبَّاسٍ ـ رضى الله عنهما ـ يُخْبِرُنَا يَقُولُ قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم لاِمْرَأَةٍ مِنَ الأَنْصَارِ سَمَّاهَا ابْنُ عَبَّاسٍ، فَنَسِيتُ اسْمَهَا ‏"‏ مَا مَنَعَكِ أَنْ تَحُجِّي مَعَنَا ‏"‏‏.‏ قَالَتْ كَانَ لَنَا نَاضِحٌ فَرَكِبَهُ أَبُو فُلاَنٍ وَابْنُهُ ـ لِزَوْجِهَا وَابْنِهَا ـ وَتَرَكَ نَاضِحًا نَنْضَحُ عَلَيْهِ قَالَ ‏"‏ فَإِذَا كَانَ رَمَضَانُ اعْتَمِرِي فِيهِ فَإِنَّ عُمْرَةً فِي رَمَضَانَ حَجَّةٌ ‏"‏‏.‏ أَوْ نَحْوًا مِمَّا قَالَ‏.‏

### Terjemahan Inggris
Narrated Ata:I heard Ibn `Abbas saying, "Allah's Messenger (ﷺ) asked an Ansari woman (Ibn `Abbas named her but `Ata' forgot her name), 'What prevented you from performing Hajj with us?' She replied, 'We have a camel and the father of so-and-so and his son (i.e. her husband and her son) rode it and left one camel for us to use for irrigation.' He said (to her), 'Perform `Umra when Ramadan comes, for `Umra in Ramadan is equal to Hajj (in reward),' or said something similar

### Keterangan sumber
- **Narrator:** Narrated Ata  
- **Hadith number:** Sahih al-Bukhari 1782  
- **In-book reference:** Book 26, Hadith 9  
- **Book:** 26 - `Umrah (Minor pilgrimage) (كتاب العمرة)  
- **Reference link:** https://sunnah.com/bukhari:1782  
- **File/page:** (sahih-bukhari-26-umrah.md, p.1)

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 27: Al-Muhsar)</strong></summary>

**Query:** According to the Book of Pilgrims Prevented from Completing the Pilgrimage (Al-Muhsar), what fidya did the Prophet (ﷺ) prescribe for Ka'b bin Ujra when lice troubled him?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages from Sahih al-Bukhari (e.g., 1795, 1724, 1723, 1566, 1725, 1718, 1553, 1276) do not mention the Book of Pilgrims Prevented from Completing the Pilgrimage (Al-Muhsar) or Ka‘b bin Ujra’s fidya.

</details>
