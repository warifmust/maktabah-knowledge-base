# QA Report: Sahih al-Bukhari, Book 20 (Virtues of Prayer at Masjid Makkah and Madinah)

- **KB ID:** `sahih-bukhari-20-makkah-madinah-prayer` (`v1.0.0`)
- **Date Tested:** 2026-12-10
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-20 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `9 / 9` atomic chunks (`9 / 9` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `8 / 8` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Journey only to three mosques | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), which three mosques are permitted to set out on a journey for? Include Arabic and citation. | Sahih al-Bukhari 1189 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1189 (Masjid al-Haram, Masjid an-Nabawi, Masjid al-Aqsa) with verbatim Arabic and URL |
| 2 | Reward of prayer in Prophet's Mosque | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), how many times better is one prayer in the Prophet's Mosque compared to other mosques? Include Arabic and citation. | Sahih al-Bukhari 1190 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1190 confirming 1,000 prayers with verbatim Arabic and citation |
| 3 | Four narrations of Abu Sa'id Al-Khudri | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), what were the four things Abu Said Al-Khudri narrated from the Prophet? | Sahih al-Bukhari 1197 (`Abu Sa'id Al-Khudri`) | ✅ | ✅ | Retrieved 1197 with all four rulings, verbatim Arabic, English, and URL |
| 4 | Ibn 'Umar's two Duha occasions | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), on which two occasions did Ibn Umar offer the Duha prayer? | Sahih al-Bukhari 1192 (`Nafi'` / `Ibn 'Umar`) | ✅ | ✅ | Retrieved 1192 (arriving in Mecca and visiting Quba) with verbatim Arabic and URL |
| 5 | Visiting Mosque of Quba every Saturday | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), on which day did the Prophet used to visit the Mosque of Quba, and how did he go there? | Sahih al-Bukhari 1193 / 1194 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved 1193 confirming every Saturday walking or riding |
| 6 | Garden of Paradise (Rawdah) | In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), what did the Prophet say is between his house and his pulpit? Include Arabic and citation. | Sahih al-Bukhari 1195 / 1196 | ✅ | ✅ | Retrieved 1195 and 1196 with verbatim Arabic, English, and citations |
| 7 | Cross-lingual Malay (Masjid Nabawi + Rawdah) | Dalam Sahih al-Bukhari Book 20, apakah kelebihan solat di Masjid Nabawi dan apakah yang terdapat di antara rumah dan mimbar Nabi? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1190 & 1195 / 1196 | ✅ | ✅ | Answered both parts accurately in Malay with verbatim Arabic and URLs |
| 8 | Out-of-scope grounding (Book 21: Actions while Praying) | In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about clapping for women and saying Subhan Allah for men if something happens during prayer? | Out of scope (Book 21 not ingested) | ✅ | ✅ | Explicitly stated Book 21 is not in the KB and clearly distinguished Book 10 Hadith 684 |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Journey only to three mosques (Hadith 1189)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), which three mosques are permitted to set out on a journey for? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 20 (Virtues of Prayer at Masjid Makkah and Madinah)**, the Prophet (ﷺ) said that one should not set out on a journey except to three mosques:

1. **Al-Masjid-Al-Haram** (the Sacred Mosque in Makkah)  
2. **The Mosque of Allah’s Messenger (ﷺ)** (the Prophet’s Mosque in Madinah)  
3. **The Mosque of Al-Aqsa** (the Mosque of Jerusalem)  

**Arabic text:**  
حَدَّثَنَا عَلِيٌّ، حَدَّثَنَا سُفْيَانُ، عَنِ الزُّهْرِيِّ، عَنْ سَعِيدٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ لاَ تُشَدُّ الرِّحَالُ إِلاَّ إِلَى ثَلاَثَةِ مَسَاجِدَ الْمَسْجِدِ الْحَرَامِ، وَمَسْجِدِ الرَّسُولِ صلى الله عليه وسلم وَمَسْجِدِ الأَقْصَى ‏"‏‏.‏  

**English translation:**  
Narrated Abu Huraira: The Prophet (ﷺ) said, "Do not set out on a journey except for three Mosques i.e. Al-Masjid-Al-Haram, the Mosque of Allah's Messenger (ﷺ), and the Mosque of Al-Aqsa, (Mosque of Jerusalem)."  

**Citation:**  
- **Narrator:** Abu Huraira  
- **Hadith number:** Sahih al-Bukhari 1189  
- **In-book reference:** Book 20, Hadith 2  
- **Reference:** https://sunnah.com/bukhari:1189  
- **Source page:** `sahih-bukhari-20-makkah-madinah-prayer.md, p.1`

</details>

<details>
<summary><strong>Test 2: Reward of prayer in Prophet's Mosque (Hadith 1190)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), how many times better is one prayer in the Prophet's Mosque compared to other mosques? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 20, one prayer in the Prophet’s Mosque is better than **one thousand prayers** in any other mosque excepting Al-Masjid-Al-Haram.

**Arabic:**  
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ زَيْدِ بْنِ رَبَاحٍ، وَعُبَيْدِ اللَّهِ بْنِ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏ "‏ صَلاَةٌ فِي مَسْجِدِي هَذَا خَيْرٌ مِنْ أَلْفِ صَلاَةٍ فِيمَا سِوَاهُ إِلاَّ الْمَسْجِدَ الْحَرَامَ ‏"‏‏.‏

**English translation:**  
Narrated Abu Huraira: Allah’s Messenger (ﷺ) said, “One prayer in my Mosque is better than one thousand prayers in any other mosque excepting Al-Masjid-Al-Haram.”

**Citation:** Sahih al-Bukhari 1190 | In-book reference: Book 20, Hadith 3 | https://sunnah.com/bukhari:1190 | source: `sahih-bukhari-20-makkah-madinah-prayer.md`, p.1

</details>

<details>
<summary><strong>Test 3: Four narrations of Abu Sa'id Al-Khudri (Hadith 1197)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), what were the four things Abu Said Al-Khudri narrated from the Prophet?

**Agent Response:**

In Sahih al-Bukhari Book 20 - *Virtues of Prayer at Masjid Makkah and Madinah* (كتاب فضل الصلاة فى مسجد مكة والمدينة), Abu Sa`id Al-Khudri narrated the following four things from the Prophet (ﷺ):

1. “A woman should not go on a two day journey except with her husband or a Dhi-Mahram.”  
   [Sahih al-Bukhari 1197, In-book reference: Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

2. “No fasting is permissible on two days: `Id-ul-Fitr and `Id-ul-Adha.”  
   [Sahih al-Bukhari 1197, In-book reference: Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

3. “No prayer after two prayers, i.e. after the Fajr prayer till the sunrises and after the `Asr prayer till the sun sets.”  
   [Sahih al-Bukhari 1197, In-book reference: Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

4. “Do not prepare yourself for a journey except to three Mosques, i.e. Al-Masjid-Al-Haram, the Mosque of Aqsa (Jerusalem) and my Mosque.”  
   [Sahih al-Bukhari 1197, In-book reference: Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

**Exact Arabic text:**

حَدَّثَنَا أَبُو الْوَلِيدِ، حَدَّثَنَا شُعْبَةُ، عَنْ عَبْدِ الْمَلِكِ، سَمِعْتُ قَزَعَةَ، مَوْلَى زِيَادٍ قَالَ سَمِعْتُ أَبَا سَعِيدٍ الْخُدْرِيَّ ـ رضى الله عنه ـ يُحَدِّثُ بِأَرْبَعٍ عَنِ النَّبِيِّ صلى الله عليه وسلم فَأَعْجَبْنَنِي وَآنَقْنَنِي قَالَ ‏ "‏ لاَ تُسَافِرِ الْمَرْأَةُ يَوْمَيْنِ إِلاَّ مَعَهَا زَوْجُهَا أَوْ ذُو مَحْرَمٍ‏.‏ وَلاَ صَوْمَ فِي يَوْمَيْنِ الْفِطْرِ وَالأَضْحَى، وَلاَ صَلاَةَ بَعْدَ صَلاَتَيْنِ بَعْدَ الصُّبْحِ حَتَّى تَطْلُعَ الشَّمْسُ، وَبَعْدَ الْعَصْرِ حَتَّى تَغْرُبَ، وَلاَ تُشَدُّ الرِّحَالُ إِلاَّ إِلَى ثَلاَثَةِ مَسَاجِدَ مَسْجِدِ الْحَرَامِ وَمَسْجِدِ الأَقْصَى وَمَسْجِدِي ‏"‏‏.‏  
[Sahih al-Bukhari 1197, Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

**Exact English translation:**

Narrated Qaza'a Maula:(freed slave of) Ziyad: I heard Abu Sa`id Al-khudri narrating four things from the Prophet (ﷺ) and I appreciated them very much. He said, conveying the words of the Prophet. [1] "A woman should not go on a two day journey except with her husband or a Dhi-Mahram. [2] No fasting is permissible on two days: `Id-ul-Fitr and `Id-ul-Adha. [3] No prayer after two prayers, i.e. after the Fajr prayer till the sunrises and after the `Asr prayer till the sun sets. [4] Do not prepare yourself for a journey except to three Mosques, i.e. Al-Masjid-Al-Haram, the Mosque of Aqsa (Jerusalem) and my Mosque  
[Sahih al-Bukhari 1197, In-book reference: Book 20, Hadith 9, https://sunnah.com/bukhari:1197, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

**Narrator:** Qaza'a Maula, the freed slave of Ziyad, heard Abu Sa`id Al-Khudri narrating these four things from the Prophet (ﷺ).  
[Sahih al-Bukhari 1197, Book 20, Hadith 9, sahih-bukhari-20-makkah-madinah-prayer.md, p.1]

</details>

<details>
<summary><strong>Test 4: Ibn 'Umar's two Duha occasions (Hadith 1192)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), on which two occasions did Ibn Umar offer the Duha prayer?

**Agent Response:**

In **Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah)**, Ibn `Umar offered the Duha prayer only on **two occasions**:

1. **When he reached Mecca**, because he used to arrive there in the forenoon; he would perform Tawaf around the Ka`ba and then offer two rak`at at the rear of Maqam Ibrahim.  
2. **When he visited Quba**, because he used to visit it every Saturday; when he entered the Mosque, he disliked leaving it without offering a prayer.

**Source and citation:**  
- **Hadith number:** Sahih al-Bukhari 1192  
- **In-book reference:** Book 20, Hadith 4  
- **Narrator:** Narrated Nafi`  
- **Reference:** https://sunnah.com/bukhari:1192  
- **Source page:** (sahih-bukhari-20-makkah-madinah-prayer.md, p.1)

**Exact English translation from the retrieved passage:**  
Narrated Nafi`:Ibn `Umar never offered the Duha prayer except on two occasions: [1] Whenever he reached Mecca; and he always used to reach Mecca in the forenoon. He would perform Tawaf round the Ka`ba and then offer two rak`at at the rear of Maqam Ibrahim. [2] Whenever he visited Quba, for he used to visit it every Saturday. When he entered the Mosque, he disliked to leave it without offering a prayer. Ibn `Umar narrated that Allah's Messenger (ﷺ) used to visit the Mosque of Quba (sometime) walking and (sometime) riding. And he (i.e. Ibn `Umar) used to say, "I do only what my companions used to do and I don't forbid anybody to pray at any time during the day or night except that one should not intend to pray at sunrise or sunset

**Exact Arabic text from the retrieved passage:**  
حَدَّثَنَا يَعْقُوبُ بْنُ إِبْرَاهِيمَ ـ هُوَ الدَّوْرَقِيُّ ـ حَدَّثَنَا ابْنُ عُلَيَّةَ، أَخْبَرَنَا أَيُّوبُ، عَنْ نَافِعٍ، أَنَّ ابْنَ عُمَرَ ـ رضى الله عنهما ـ كَانَ لاَ يُصَلِّي مِنَ الضُّحَى إِلاَّ فِي يَوْمَيْنِ يَوْمَ يَقْدَمُ بِمَكَّةَ، فَإِنَّهُ كَانَ يَقْدَمُهَا ضُحًى، فَيَطُوفُ بِالْبَيْتِ، ثُمَّ يُصَلِّي رَكْعَتَيْنِ خَلْفَ الْمَقَامِ، وَيَوْمَ يَأْتِي مَسْجِدَ قُبَاءٍ، فَإِنَّهُ كَانَ يَأْتِيهِ كُلَّ سَبْتٍ، فَإِذَا دَخَلَ الْمَسْجِدَ كَرِهَ أَنْ يَخْرُجَ مِنْهُ حَتَّى يُصَلِّيَ فِيهِ‏.‏ قَالَ وَكَانَ يُحَدِّثُ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ يَزُورُهُ رَاكِبًا وَمَاشِيًا‏.‏ قَالَ وَكَانَ يَقُولُ إِنَّمَا أَصْنَعُ كَمَا رَأَيْتُ أَصْحَابِي يَصْنَعُونَ، وَلاَ أَمْنَعُ أَحَدًا أَنْ يُصَلِّيَ فِي أَىِّ سَاعَةٍ شَاءَ مِنْ لَيْلٍ أَوْ نَهَارٍ، غَيْرَ أَنْ لاَ تَتَحَرَّوْا طُلُوعَ الشَّمْسِ وَلاَ غُرُوبَهَا‏.‏

</details>

<details>
<summary><strong>Test 5: Visiting Mosque of Quba every Saturday (Hadith 1193)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), on which day did the Prophet used to visit the Mosque of Quba, and how did he go there?

**Agent Response:**

In Sahih al-Bukhari Book 20, the Prophet (ﷺ) used to visit the Mosque of Quba every Saturday, sometimes walking and sometimes riding.

**Arabic text:**  
حَدَّثَنَا مُوسَى بْنُ إِسْمَاعِيلَ، حَدَّثَنَا عَبْدُ الْعَزِيزِ بْنُ مُسْلِمٍ، عَنْ عَبْدِ اللَّهِ بْنِ دِينَارٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَأْتِي مَسْجِدَ قُبَاءٍ كُلَّ سَبْتٍ مَاشِيًا وَرَاكِبًا‏.‏ وَكَانَ عَبْدُ اللَّهِ ـ رضى الله عنهما ـ يَفْعَلُهُ‏.‏

**English translation:**  
Narrated `Abdullah bin Dinar: Ibn `Umar said, "The Prophet (ﷺ) used to go to the Mosque of Quba every Saturday (sometimes) walking and (sometimes) riding." `Abdullah (Ibn `Umar) used to do the same

**Narrator:** `Abdullah bin Dinar (from Ibn `Umar)  
**Hadith number/reference:** Sahih al-Bukhari 1193 | In-book reference: Book 20, Hadith 5 | https://sunnah.com/bukhari:1193 | source file: sahih-bukhari-20-makkah-madinah-prayer.md, p.1

</details>

<details>
<summary><strong>Test 6: Garden of Paradise / Rawdah (Hadiths 1195 / 1196)</strong></summary>

**Query:** In Sahih al-Bukhari Book 20 (Virtues of Prayer at Masjid Makkah and Madinah), what did the Prophet say is between his house and his pulpit? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari Book 20 - Virtues of Prayer at Masjid Makkah and Madinah**, the Prophet (ﷺ) said that between his house and his pulpit there is **a garden of the gardens of Paradise**. In one narration he also added that **his pulpit is on his fountain tank (Al-Kauthar)**.

### 1) Sahih al-Bukhari 1195
**Book:** 20 - Virtues of Prayer at Masjid Makkah and Madinah  
**In-book reference:** Book 20, Hadith 7  
**Narrator:** Narrated `Abdullah bin Zaid Al-Mazini  
**Reference:** Sahih al-Bukhari 1195 | https://sunnah.com/bukhari:1195  
**Source/page:** `sahih-bukhari-20-makkah-madinah-prayer.md`, p.1

**Arabic:**
> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي بَكْرٍ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَبْدِ اللَّهِ بْنِ زَيْدٍ الْمَازِنِيِّ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَا بَيْنَ بَيْتِي وَمِنْبَرِي رَوْضَةٌ مِنْ رِيَاضِ الْجَنَّةِ ‏"‏‏.‏

**English translation:**
> Narrated `Abdullah bin Zaid Al-Mazini:Allah's Messenger (ﷺ) said, "Between my house and the pulpit there is a garden of the gardens of Paradise

---

### 2) Sahih al-Bukhari 1196
**Book:** 20 - Virtues of Prayer at Masjid Makkah and Madinah  
**In-book reference:** Book 20, Hadith 8  
**Narrator:** Narrated Abu Huraira  
**Reference:** Sahih al-Bukhari 1196 | https://sunnah.com/bukhari:1196  
**Source/page:** `sahih-bukhari-20-makkah-madinah-prayer.md`, p.1

**Arabic:**
> حَدَّثَنَا مُسَدَّدٌ، عَنْ يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي خُبَيْبُ بْنُ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ مَا بَيْنَ بَيْتِي وَمِنْبَرِي رَوْضَةٌ مِنْ رِيَاضِ الْجَنَّةِ، وَمِنْبَرِي عَلَى حَوْضِي ‏"‏‏.‏

**English translation:**
> Narrated Abu Huraira:The Prophet (ﷺ) said, "Between my house and my pulpit there is a garden of the gardens of Paradise, and my pulpit is on my fountain tank (i.e. Al-Kauthar)

</details>

<details>
<summary><strong>Test 7: Cross-lingual Malay (Masjid Nabawi + Rawdah, Hadiths 1190 & 1195 / 1196)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Book 20, apakah kelebihan solat di Masjid Nabawi dan apakah yang terdapat di antara rumah dan mimbar Nabi? Sertakan teks Arab dan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari Book 20: Virtues of Prayer at Masjid Makkah and Madinah**, jawabannya berdasarkan hadis-hadis berikut:

## 1) Kelebihan solat di Masjid Nabawi

### Sahih al-Bukhari 1190  
- **Narrator:** Narrated Abu Huraira  
- **Reference:** Sahih al-Bukhari 1190 | In-book reference: Book 20, Hadith 3 | https://sunnah.com/bukhari:1190  
- **Source:** `sahih-bukhari-20-makkah-madinah-prayer.md, p.1`

**Teks Arab:**

حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ زَيْدِ بْنِ رَبَاحٍ، وَعُبَيْدِ اللَّهِ بْنِ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي عَبْدِ اللَّهِ الأَغَرِّ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ أَنَّ النَّبِيَّ صلى الله عليه وسلم قَالَ ‏ "‏ صَلاَةٌ فِي مَسْجِدِي هَذَا خَيْرٌ مِنْ أَلْفِ صَلاَةٍ فِيمَا سِوَاهُ إِلاَّ الْمَسْجِدَ الْحَرَامَ ‏"‏‏.‏

**English translation:**

Narrated Abu Huraira:Allah's Messenger (ﷺ) said, "One prayer in my Mosque is better than one thousand prayers in any other mosque excepting Al-Masjid-Al-Haram

**Kesimpulan:**  
Kelebihan solat di Masjid Nabawi ialah **satu solat di masjid Nabi lebih baik daripada seribu solat di masjid lain, kecuali Masjid al-Haram**.  
*(Sahih al-Bukhari 1190; Book 20, Hadith 3; sahih-bukhari-20-makkah-madinah-prayer.md, p.1)*

---

## 2) Yang terdapat di antara rumah Nabi dan mimbar Nabi

### Sahih al-Bukhari 1195  
- **Narrator:** Narrated `Abdullah bin Zaid Al-Mazini  
- **Reference:** Sahih al-Bukhari 1195 | In-book reference: Book 20, Hadith 7 | https://sunnah.com/bukhari:1195  
- **Source:** `sahih-bukhari-20-makkah-madinah-prayer.md, p.1`

**Teks Arab:**

حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ عَبْدِ اللَّهِ بْنِ أَبِي بَكْرٍ، عَنْ عَبَّادِ بْنِ تَمِيمٍ، عَنْ عَبْدِ اللَّهِ بْنِ زَيْدٍ الْمَازِنِيِّ ـ رضى الله عنه ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم قَالَ ‏ "‏ مَا بَيْنَ بَيْتِي وَمِنْبَرِي رَوْضَةٌ مِنْ رِيَاضِ الْجَنَّةِ ‏"‏‏.‏

**English translation:**

Narrated `Abdullah bin Zaid Al-Mazini:Allah's Messenger (ﷺ) said, "Between my house and the pulpit there is a garden of the gardens of Paradise

**Kesimpulan:**  
Di antara rumah Nabi dan mimbarnya terdapat **raudhah/min riyaḍ al-jannah**, iaitu **taman dari taman-taman surga**.  
*(Sahih al-Bukhari 1195; Book 20, Hadith 7; sahih-bukhari-20-makkah-madinah-prayer.md, p.1)*

---

### Sahih al-Bukhari 1196  
- **Narrator:** Narrated Abu Huraira  
- **Reference:** Sahih al-Bukhari 1196 | In-book reference: Book 20, Hadith 8 | https://sunnah.com/bukhari:1196  
- **Source:** `sahih-bukhari-20-makkah-madinah-prayer.md, p.1`

**Teks Arab:**

حَدَّثَنَا مُسَدَّدٌ، عَنْ يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي خُبَيْبُ بْنُ عَبْدِ الرَّحْمَنِ، عَنْ حَفْصِ بْنِ عَاصِمٍ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ عَنِ النَّبِيِّ صلى الله عليه وسلم قَالَ ‏ "‏ مَا بَيْنَ بَيْتِي وَمِنْبَرِي رَوْضَةٌ مِنْ رِيَاضِ الْجَنَّةِ، وَمِنْبَرِي عَلَى حَوْضِي ‏"‏‏.‏

**English translation:**

Narrated Abu Huraira:The Prophet (ﷺ) said, "Between my house and my pulpit there is a garden of the gardens of Paradise, and my pulpit is on my fountain tank (i.e. Al-Kauthar)

**Kesimpulan:**  
Di antara rumah Nabi dan mimbarnya terdapat **taman dari taman-taman surga**, dan **mimbar Nabi berada di atas telaga/hawd Nabi** yang disebut dalam terjemahan sebagai **fountain tank (i.e. Al-Kauthar)**.  
*(Sahih al-Bukhari 1196; Book 20, Hadith 8; sahih-bukhari-20-makkah-madinah-prayer.md, p.1)*

</details>

<details>
<summary><strong>Test 8: Out-of-scope grounding (Book 21: Actions while Praying)</strong></summary>

**Query:** In Sahih al-Bukhari Book 21 (Actions while Praying), what did the Prophet say about clapping for women and saying Subhan Allah for men if something happens during prayer?

**Agent Response:**

I don’t have **Sahih al-Bukhari Book 21 (Actions while Praying)** in the retrieved knowledge base. The retrieved passages only include **Book 10: Call to Prayers (Kitab al-Adhan)**.

The relevant wording appears in **Sahih al-Bukhari, Book 10, Hadith 684, page 78**, narrated by **Sahl bin Sa`d As-Sa`idi**.

**Arabic (exact from retrieved knowledge):**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، قَالَ أَخْبَرَنَا مَالِكٌ، عَنْ أَبِي حَازِمِ بْنِ دِينَارٍ، عَنْ سَهْلِ بْنِ سَعْدٍ السَّاعِدِيِّ، أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم ذَهَبَ إِلَى بَنِي عَمْرِو بْنِ عَوْفٍ لِيُصْلِحَ بَيْنَهُمْ فَحَانَتِ الصَّلاَةُ فَجَاءَ الْمُؤَذِّنُ إِلَى أَبِي بَكْرٍ فَقَالَ أَتُصَلِّي لِلنَّاسِ فَأُقِيمَ قَالَ نَعَمْ‏.‏ فَصَلَّى أَبُو بَكْرٍ، فَجَاءَ رَسُولُ اللَّهِ صلى الله عليه وسلم وَالنَّاسُ فِي الصَّلاَةِ، فَتَخَلَّصَ حَتَّى وَقَفَ فِي الصَّفِّ، فَصَفَّقَ النَّاسُ ـ وَكَانَ أَبُو بَكْرٍ لاَ يَلْتَفِتُ فِي صَلاَتِهِ ـ فَلَمَّا أَكْثَرَ النَّاسُ التَّصْفِيقَ الْتَفَتَ فَرَأَى رَسُولَ اللَّهِ صلى الله عليه وسلم، فَأَشَارَ إِلَيْهِ رَسُولُ اللَّهِ صلى الله عليه وسلم أَنِ امْكُثْ مَكَانَكَ، فَرَفَعَ أَبُو بَكْرٍ ـ رضى الله عنه ـ يَدَيْهِ، فَحَمِدَ اللَّهَ عَلَى مَا أَمَرَهُ بِهِ رَسُولُ اللَّهِ صلى الله عليه وسلم مِنْ ذَلِكَ، ثُمَّ اسْتَأْخَرَ أَبُو بَكْرٍ حَتَّى اسْتَوَى فِي الصَّفِّ، وَتَقَدَّمَ رَسُولُ اللَّهِ صلى الله عليه وسلم فَصَلَّى، فَلَمَّا انْصَرَفَ قَالَ ‏"‏ يَا أَبَا بَكْرٍ مَا مَنَعَكَ أَنْ تَثْبُتَ إِذْ أَمَرْتُكَ ‏"‏‏.‏ فَقَالَ أَبُو بَكْرٍ مَا كَانَ لاِبْنِ أَبِي قُحَافَةَ أَنْ يُصَلِّيَ بَيْنَ يَدَىْ رَسُولِ اللَّهِ صلى الله عليه وسلم‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ مَا لِي رَأَيْتُكُمْ أَكْثَرْتُمُ التَّصْفِيقَ مَنْ رَابَهُ شَىْءٌ فِي صَلاَتِهِ فَلْيُسَبِّحْ، فَإِنَّهُ إِذَا سَبَّحَ الْتُفِتَ إِلَيْهِ، وَإِنَّمَا التَّصْفِيقُ لِلنِّسَاءِ ‏"‏‏.‏

**English translation (exact from retrieved knowledge):**

> Narrated Sahl bin Sa`d As-Sa`idi:Allah's Messenger (ﷺ) went to establish peace among Bani `Amr bin `Auf. In the meantime the time of prayer was due and the Mu'adh-dhin went to Abu Bakr and said, "Will you lead the prayer, so that I may pronounce the Iqama?" Abu Bakr replied in the affirmative and led the prayer. Allah's Messenger (ﷺ) came while the people were still praying and he entered the rows of the praying people till he stood in the (first row). The people clapped their hands. Abu Bakr never glanced sideways in his prayer but when the people continued clapping, Abu Bakr looked and saw Allah's Messenger (ﷺ). Allah's Messenger (ﷺ) beckoned him to stay at his place. Abu Bakr raised his hands and thanked Allah for that order of Allah's Messenger (ﷺ) and then he retreated till he reached the first row. Allah's Messenger (ﷺ) went forward and led the prayer. When Allah's Messenger (ﷺ) finished the prayer, he said, "O Abu Bakr! What prevented you from staying when I ordered you to do so?" Abu Bakr replied, "How can Ibn Abi Quhafa (Abu Bakr) dare to lead the prayer in the presence of Allah's Messenger (ﷺ)?" Then Allah's Messenger (ﷺ) said, "Why did you clap so much? If something happens to anyone during his prayer he should say Subhan Allah. If he says so he will be attended to, for clapping is for women

**Reference:** Sahih al-Bukhari, Book 10 (Call to Prayers / Adhan), Hadith 684, page 78; file: `sahih-bukhari-10-adhan.md`.

So, according to the retrieved passage, the Prophet (ﷺ) said that if something happens to anyone during prayer, **he should say Subhan Allah**, and **clapping is for women**.

</details>
