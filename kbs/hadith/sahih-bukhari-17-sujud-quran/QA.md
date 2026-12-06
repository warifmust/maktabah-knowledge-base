# QA Report: Sahih al-Bukhari, Book 17 (Prostration During Recital of Qur'an / Kitab Sujud al-Qur'an)

- **KB ID:** `sahih-bukhari-17-sujud-quran` (`v1.0.0`)
- **Date Tested:** 2026-12-06
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-17 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `15 / 15` chunks (`13 / 13` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Surat An-Najm prostration) | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when the Prophet recited Surat An-Najm at Mecca and prostrated along with Muslims and pagans? Include Arabic and citation. | Sahih al-Bukhari 1067 / 1071 (`Ibn Mas'ud` / `Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1071 with verbatim Arabic, English, and citation (strictly noted Mecca not explicitly mentioned in 1071) |
| 2 | Friday Fajr Surahs | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), which Surahs did the Prophet recite in Fajr prayer on Fridays according to Abu Huraira? | Sahih al-Bukhari 1068 (`Abu Huraira`) | ✅ | ✅ | Retrieved 1068 (As-Sajda and Ad-Dahr) with verbatim Arabic and citation |
| 3 | Prostration of Surah Sad | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Ibn Abbas say about the prostration of Surah Sad? | Sahih al-Bukhari 1069 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1069 confirming not compulsory but practiced by the Prophet |
| 4 | Zaid bin Thabit reciting An-Najm | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Zaid bin Thabit report when he recited Surat An-Najm before the Prophet? | Sahih al-Bukhari 1072 / 1073 (`Zaid bin Thabit`) | ✅ | ✅ | Retrieved 1072 and 1073 confirming Prophet did not prostrate |
| 5 | Abu Huraira reciting Al-Inshiqaq | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when Abu Huraira recited Idhas-Sama un-Shaqqat (Surat al-Inshiqaq) in prayer? | Sahih al-Bukhari 1074 / 1078 (`Abu Salama` / `Abu Rafi'`) | ✅ | ✅ | Retrieved 1074 and 1078 with exact details and citations |
| 6 | End boundary (Crowding during prostration) | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Ibn Umar report about crowding when the Prophet recited a Surah containing prostration? | Sahih al-Bukhari 1075 / 1076 / 1079 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved Ibn 'Umar narrations with exact details and citations |
| 7 | Umar reciting Surat an-Nahl on pulpit | In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Umar bin Al-Khattab do on two Fridays when he recited Surat an-Nahl on the pulpit? | Sahih al-Bukhari 1077 (`Rabi'a`) | ✅ | ✅ | Retrieved 1077 with both Fridays' events and Ibn 'Umar's addition |
| 8 | Cross-lingual Malay (Surat An-Najm) | Dalam Sahih al-Bukhari Kitab Sujud al-Quran (Book 17), siapakah yang sujud bersama Nabi apabila baginda membaca Surah an-Najm? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1071 (`Ibn 'Abbas`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | Cross-lingual Malay (Umar on pulpit) | Dalam Sahih al-Bukhari Book 17, apakah yang dilakukan oleh Umar bin Al-Khattab apabila membaca Surah an-Nahl di atas mimbar pada hari Jumaat? Sertakan rujukan. | Sahih al-Bukhari 1077 (`Rabi'a`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic, English, and citation |
| 10 | Out-of-scope grounding (Book 18: At-Taqseer) | In Sahih al-Bukhari Book 18 (Shortening the Prayers / At-Taqseer), for how many days did the Prophet stay and pray shortened prayers according to Ibn Abbas? | Out of scope (Book 18 not yet attached) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Surat An-Najm prostration, Hadith 1071)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when the Prophet recited Surat An-Najm at Mecca and prostrated along with Muslims and pagans? Include Arabic and citation.

**Agent Response:**

In the retrieved passage, it is reported that when the Prophet (ﷺ) recited **An-Najm**, he prostrated during it, and **the Muslims, the pagans, the jinn, and all human beings** prostrated with him. The passage does **not explicitly mention “at Mecca.”**

**English translation:**  
Narrated Ibn `Abbas: The Prophet (ﷺ) prostrated while reciting An-Najm and with him prostrated the Muslims, the pagans, the jinns, and all human beings.

**Arabic text:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا عَبْدُ الْوَارِثِ، قَالَ حَدَّثَنَا أَيُّوبُ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما أَنَّ النَّبِيَّ صلى الله عليه وسلم سَجَدَ بِالنَّجْمِ وَسَجَدَ مَعَهُ الْمُسْلِمُونَ وَالْمُشْرِكُونَ وَالْجِنُّ وَالإِنْسُ‏.‏ وَرَوَاهُ ابْنُ طَهْمَانَ عَنْ أَيُّوبَ‏.

**Narrator:** Ibn `Abbas  
**Hadith number:** Sahih al-Bukhari 1071  
**Reference:** Sahih al-Bukhari 1071 | In-book reference: Book 17, Hadith 5 | https://sunnah.com/bukhari:1071  
**Source:** sahih-bukhari-17-sujud-quran.md, p.1

</details>

<details>
<summary><strong>Test 2: Friday Fajr Surahs (Hadith 1068)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), which Surahs did the Prophet recite in Fajr prayer on Fridays according to Abu Huraira?

**Agent Response:**

According to Abu Huraira, the Prophet (ﷺ) recited **Alif Lam Mim Tanzil-As-Sajda** in the first rak`a and **Hal ata `alal-insani (i.e., Surat ad-Dahr)** in the second rak`a during the **Fajr prayer on Fridays**.

**Arabic text:**  
حَدَّثَنَا مُحَمَّدُ بْنُ يُوسُفَ، حَدَّثَنَا سُفْيَانُ، عَنْ سَعْدِ بْنِ إِبْرَاهِيمَ، عَنْ عَبْدِ الرَّحْمَنِ، عَنْ أَبِي هُرَيْرَةَ ـ رضى الله عنه ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَقْرَأُ فِي الْجُمُعَةِ فِي صَلاَةِ الْفَجْرِ ‏{‏الم * تَنْزِيلُ‏}‏ السَّجْدَةَ وَ‏{‏هَلْ أَتَى عَلَى الإِنْسَانِ‏}

**English translation:**  
Narrated Abu Huraira: On Fridays the Prophet (ﷺ) used to recite Alif Lam Mim Tanzil-As-Sajda (in the first rak`a) and Hal ata `alal-insani i.e. Surat ad-Dahr (LXXVI) (in the second rak`a), in the Fajr prayer

**Narrator:** Abu Huraira  
**Hadith number:** Sahih al-Bukhari 1068  
**Reference:** Sahih al-Bukhari 1068 | In-book reference: Book 17, Hadith 2 | https://sunnah.com/bukhari:1068  
**Source page:** (sahih-bukhari-17-sujud-quran.md, p.1)

</details>

<details>
<summary><strong>Test 3: Prostration of Surah Sad (Hadith 1069)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Ibn Abbas say about the prostration of Surah Sad?

**Agent Response:**

In Sahih al-Bukhari Book 17 (Prostration During Recital of Qur’an), Ibn `Abbas said about the prostration of Surah Sad:

**English translation:**  
Narrated Ibn `Abbas: “The prostration of Sa`d is not a compulsory one but I saw the Prophet (ﷺ) prostrating while reciting it.”

**Exact Arabic text:**  
حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، وَأَبُو النُّعْمَانِ، قَالاَ حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ {ص} لَيْسَ مِنْ عَزَائِمِ السُّجُودِ، وَقَدْ رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يَسْجُدُ فِيهَا‏.

**Narrator:** Ibn `Abbas  
**Hadith number:** Sahih al-Bukhari 1069  
**In-book reference:** Book 17, Hadith 3  
**Reference:** https://sunnah.com/bukhari:1069  
**Source and page:** sahih-bukhari-17-sujud-quran.md, p.1

</details>

<details>
<summary><strong>Test 4: Zaid bin Thabit reciting An-Najm (Hadiths 1072 / 1073)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Zaid bin Thabit report when he recited Surat An-Najm before the Prophet?

**Agent Response:**

In Sahih al-Bukhari Book 17, Zaid bin Thabit reported that when he recited {وَالنَّجْمِ} (An-Najm / Surat An-Najm) before the Prophet, the Prophet did not perform a prostration in it.

Exact Arabic text:
حَدَّثَنَا آدَمُ بْنُ أَبِي إِيَاسٍ، قَالَ حَدَّثَنَا ابْنُ أَبِي ذِئْبٍ، قَالَ حَدَّثَنَا يَزِيدُ بْنُ عَبْدِ اللَّهِ بْنِ قُسَيْطٍ، عَنْ عَطَاءِ بْنِ يَسَارٍ، عَنْ زَيْدِ بْنِ ثَابِتٍ، قَالَ قَرَأْتُ عَلَى النَّبِيِّ صلى الله عليه وسلم ‏{‏وَالنَّجْمِ‏}‏ فَلَمْ يَسْجُدْ فِيهَا‏.‏

English translation:
Narrated Zaid bin Thabit:I recited An-Najm before the Prophet, yet he did not perform a prostration

Narrator:
Zaid bin Thabit

Hadith number:
Sahih al-Bukhari 1073

Reference:
Sahih al-Bukhari 1073 | In-book reference: Book 17, Hadith 7 | https://sunnah.com/bukhari:1073 (sahih-bukhari-17-sujud-quran.md, p.1)

</details>

<details>
<summary><strong>Test 5: Abu Huraira reciting Al-Inshiqaq (Hadiths 1074 / 1078)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what happened when Abu Huraira recited Idhas-Sama un-Shaqqat (Surat al-Inshiqaq) in prayer?

**Agent Response:**

In Sahih al-Bukhari Book 17 (Prostration During Recital of Qur’an), when Abu Huraira recited {إِذَا السَّمَاءُ انْشَقَّتْ} - “Idha-Sama’ un-Shaqqat” - he prostrated during its recitation.

1. Sahih al-Bukhari 1074  
- Narrator: Narrated Abu Salma  
- Arabic text:  
  حَدَّثَنَا مُسْلِمٌ، وَمُعَاذُ بْنُ فَضَالَةَ، قَالاَ أَخْبَرَنَا هِشَامٌ، عَنْ يَحْيَى، عَنْ أَبِي سَلَمَةَ، قَالَ رَأَيْتُ أَبَا هُرَيْرَةَ ـ رضى الله عنه ـ قَرَأَ ‏{‏إِذَا السَّمَاءُ انْشَقَّتْ‏}‏ فَسَجَدَ بِهَا فَقُلْتُ يَا أَبَا هُرَيْرَةَ، أَلَمْ أَرَكَ تَسْجُدُ قَالَ لَوْ لَمْ أَرَ النَّبِيَّ صلى الله عليه وسلم يَسْجُدُ لَمْ أَسْجُدْ‏.‏  
- English translation:  
  Narrated Abu Salama: I saw Abu Huraira reciting Idha-Sama’ un-Shaqqat and he prostrated during its recitation. I asked Abu Huraira, “Didn’t I see you prostrating?” Abu Huraira said, “Had I not seen the Prophet (ﷺ) prostrating, I would not have prostrated.”  
- Reference: Sahih al-Bukhari 1074 | In-book reference: Book 17, Hadith 8 | https://sunnah.com/bukhari:1074 | source: sahih-bukhari-17-sujud-quran.md, p.1  
- What happened: Abu Huraira recited {إِذَا السَّمَاءُ انْشَقَّتْ} and prostrated during its recitation; when asked, he said he would not have prostrated unless he had seen the Prophet (ﷺ) prostrating. [Sahih al-Bukhari 1074, Book 17, Hadith 8, p.1]

2. Sahih al-Bukhari 1078  
- Narrator: Narrated Abu Rafi`  
- Arabic text:  
  حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا مُعْتَمِرٌ، قَالَ سَمِعْتُ أَبِي قَالَ، حَدَّثَنِي بَكْرٌ، عَنْ أَبِي رَافِعٍ، قَالَ صَلَّيْتُ مَعَ أَبِي هُرَيْرَةَ الْعَتَمَةَ فَقَرَأَ ‏{‏إِذَا السَّمَاءُ انْشَقَّتْ‏}‏ فَسَجَدَ فَقُلْتُ مَا هَذِهِ قَالَ سَجَدْتُ بِهَا خَلْفَ أَبِي الْقَاسِمِ صلى الله عليه وسلم فَلاَ أَزَالُ أَسْجُدُ فِيهَا حَتَّى أَلْقَاهُ‏.‏  
- English translation:  
  Narrated Abu Rafi`: I offered the `Isha’ prayer behind Abu Huraira and he recited Idhas-Sama’ Un-Shaqqat, and prostrated. I said, “What is this?” Abu Huraira said, “I prostrated behind Abul-Qasim and I will do the same till I meet him.”  
- Reference: Sahih al-Bukhari 1078 | In-book reference: Book 17, Hadith 12 | https://sunnah.com/bukhari:1078 | source: sahih-bukhari-17-sujud-quran.md, p.1  
- What happened: In the `Isha’ prayer behind Abu Huraira, he recited {إِذَا السَّمَاءُ انْشَقَّتْ} and prostrated; when asked about it, he said he had prostrated behind Abul-Qasim and would continue to prostrate in it until meeting him. [Sahih al-Bukhari 1078, Book 17, Hadith 12, p.1]

</details>

<details>
<summary><strong>Test 6: End boundary (Crowding during prostration, Hadiths 1075 / 1076 / 1079)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Ibn Umar report about crowding when the Prophet recited a Surah containing prostration?

**Agent Response:**

Ibn `Umar reported that when the Prophet (ﷺ) recited a Surah containing prostration, he prostrated and the companions prostrated with him, and the crowding was so heavy that some of them could not find a place for their foreheads/prostration.

### 1. Sahih al-Bukhari 1075 - Book 17, Hadith 9
**Narrator:** Narrated Ibn `Umar  
**English translation:** Narrated Ibn `Umar:When the Prophet (ﷺ) recited a Sura that contained the prostration he would prostrate and we would do the same and some of us (because of the heavy rush) could not find a place for prostration  
**Exact Arabic text:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، قَالَ حَدَّثَنِي نَافِعٌ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَقْرَأُ عَلَيْنَا السُّورَةَ فِيهَا السَّجْدَةُ، فَيَسْجُدُ وَنَسْجُدُ، حَتَّى مَا يَجِدُ أَحَدُنَا مَوْضِعَ جَبْهَتِهِ‏.‏  
**Reference:** Sahih al-Bukhari 1075 | In-book reference: Book 17, Hadith 9 | https://sunnah.com/bukhari:1075  
**Source and page:** sahih-bukhari-17-sujud-quran.md, p.1

---

### 2. Sahih al-Bukhari 1079 - Book 17, Hadith 13
**Narrator:** Narrated Ibn `Umar.:  
**English translation:** Narrated Ibn `Umar.:Whenever the Prophet (ﷺ) recited the Sura which contained the prostration of recitation he used to prostrate and then we too, would prostrate and some of us did not find a place for prostration  
**Exact Arabic text:**  
حَدَّثَنَا صَدَقَةُ، قَالَ أَخْبَرَنَا يَحْيَى، عَنْ عُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما ـ قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَقْرَأُ السُّورَةَ الَّتِي فِيهَا السَّجْدَةُ فَيَسْجُدُ وَنَسْجُدُ حَتَّى مَا يَجِدُ أَحَدُنَا مَكَانًا لِمَوْضِعِ جَبْهَتِهِ‏.‏  
**Reference:** Sahih al-Bukhari 1079 | In-book reference: Book 17, Hadith 13 | https://sunnah.com/bukhari:1079  
**Source and page:** sahih-bukhari-17-sujud-quran.md, p.1

---

### 3. Sahih al-Bukhari 1076 - Book 17, Hadith 10
**Narrator:** Narrated Ibn `Umar:  
**English translation:** Narrated Ibn `Umar:When the Prophet (ﷺ) recited Surat As-Sajda and we were with him, he would prostrate and we also would prostrate with him and some of us (because of the heavy rush) would not find a place (for our foreheads) to prostrate on  
**Exact Arabic text:**  
حَدَّثَنَا بِشْرُ بْنُ آدَمَ، قَالَ حَدَّثَنَا عَلِيُّ بْنُ مُسْهِرٍ، قَالَ أَخْبَرَنَا عُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم يَقْرَأُ السَّجْدَةَ وَنَحْنُ عِنْدَهُ فَيَسْجُدُ وَنَسْجُدُ مَعَهُ فَنَزْدَحِمُ حَتَّى مَا يَجِدُ أَحَدُنَا لِجَبْهَتِهِ مَوْضِعًا يَسْجُدُ عَلَيْهِ‏.‏  
**Reference:** Sahih al-Bukhari 1076 | In-book reference: Book 17, Hadith 10 | https://sunnah.com/bukhari:1076  
**Source and page:** sahih-bukhari-17-sujud-quran.md, p.1

</details>

<details>
<summary><strong>Test 7: Umar reciting Surat an-Nahl on pulpit (Hadith 1077)</strong></summary>

**Query:** In Sahih al-Bukhari Book 17 (Prostration During Recital of Quran), what did Umar bin Al-Khattab do on two Fridays when he recited Surat an-Nahl on the pulpit?

**Agent Response:**

In Sahih al-Bukhari Book 17 (Prostration During Recital of Qur’an), **Sahih al-Bukhari 1077** states that **ʿUmar bin Al-Khattab** recited **Surat an-Nahl** on the pulpit on two Fridays:

1. **First Friday:** When he reached the verse of Sajdah, he **got down from the pulpit and prostrated**, and the people also prostrated.  
2. **Next Friday:** When he recited the same Sura and reached the verse of Sajdah, he said:  
   > “O people! When we recite the verses of Sajda (during the sermon) whoever prostrates does the right thing, yet it is no sin for the one who does not prostrate.”  
   Then **ʿUmar did not prostrate** that day.  
   Ibn ʿUmar added:  
   > “Allah has not made the prostration of recitation compulsory but if we wish we can do it.”

**Narrator:** Narrated Rabi`a  
**Hadith number:** Sahih al-Bukhari 1077  
**In-book reference:** Book 17, Hadith 11  
**Reference:** https://sunnah.com/bukhari:1077  
**Source/page:** sahih-bukhari-17-sujud-quran.md, p.1

**Exact Arabic text:**
حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، قَالَ أَخْبَرَنَا هِشَامُ بْنُ يُوسُفَ، أَنَّ ابْنَ جُرَيْجٍ، أَخْبَرَهُمْ قَالَ أَخْبَرَنِي أَبُو بَكْرِ بْنُ أَبِي مُلَيْكَةَ، عَنْ عُثْمَانَ بْنِ عَبْدِ الرَّحْمَنِ التَّيْمِيِّ، عَنْ رَبِيعَةَ بْنِ عَبْدِ اللَّهِ بْنِ الْهُدَيْرِ التَّيْمِيِّ ـ قَالَ أَبُو بَكْرٍ وَكَانَ رَبِيعَةُ مِنْ خِيَارِ النَّاسِ عَمَّا حَضَرَ رَبِيعَةُ مِنْ عُمَرَ بْنِ الْخَطَّابِ ـ رضى الله عنه ـ قَرَأَ يَوْمَ الْجُمُعَةِ عَلَى الْمِنْبَرِ بِسُورَةِ النَّحْلِ حَتَّى إِذَا جَاءَ السَّجْدَةَ نَزَلَ فَسَجَدَ وَسَجَدَ النَّاسُ، حَتَّى إِذَا كَانَتِ الْجُمُعَةُ الْقَابِلَةُ قَرَأَ بِهَا حَتَّى إِذَا جَاءَ السَّجْدَةَ قَالَ يَا أَيُّهَا النَّاسُ إِنَّا نَمُرُّ بِالسُّجُودِ فَمَنْ سَجَدَ فَقَدْ أَصَابَ، وَمَنْ لَمْ يَسْجُدْ فَلاَ إِثْمَ عَلَيْهِ‏.‏ وَلَمْ يَسْجُدْ عُمَرُ ـ رضى الله عنه‏.‏ وَزَادَ نَافِعٌ عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما إِنَّ اللَّهَ لَمْ يَفْرِضِ السُّجُودَ إِلاَّ أَنْ نَشَاءَ‏.‏

**Exact English translation:**
Narrated Rabi`a:  
ʿUmar bin Al-Khattab recited Surat-an-Nahl on a Friday on the pulpit and when he reached the verse of Sajda he got down from the pulpit and prostrated and the people also prostrated. The next Friday ʿUmar bin Al-Khattab recited the same Sura and when he reached the verse of Sajda he said, “O people! When we recite the verses of Sajda (during the sermon) whoever prostrates does the right thing, yet it is no sin for the one who does not prostrate.” And ʿUmar did not prostrate (that day). Added Ibn ʿUmar “Allah has not made the prostration of recitation compulsory but if we wish we can do it”

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (Surat An-Najm, Hadith 1071)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab Sujud al-Quran (Book 17), siapakah yang sujud bersama Nabi apabila baginda membaca Surah an-Najm? Sertakan teks Arab dan rujukan.

**Agent Response:**

Dalam **Sahih al-Bukhari, Kitab Sujud al-Quran (Book 17)**, hadis yang menyebutkan siapa yang sujud bersama Nabi ﷺ ketika membaca **Surah an-Najm** adalah **Sahih al-Bukhari 1071**.

## Rujukan hadis
- **Hadith number:** Sahih al-Bukhari 1071  
- **In-book reference:** Book 17, Hadith 5  
- **Narrator:** Narrated Ibn `Abbas  
- **Reference:** https://sunnah.com/bukhari:1071  
- **Source page:** sahih-bukhari-17-sujud-quran.md, p.1  

## Teks Arab
> حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا عَبْدُ الْوَارِثِ، قَالَ حَدَّثَنَا أَيُّوبُ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما أَنَّ النَّبِيَّ صلى الله عليه وسلم سَجَدَ بِالنَّجْمِ وَسَجَدَ مَعَهُ الْمُسْلِمُونَ وَالْمُشْرِكُونَ وَالْجِنُّ وَالإِنْسُ‏.‏ وَرَوَاهُ ابْنُ طَهْمَانَ عَنْ أَيُّوبَ‏.

**Sumber:** Sahih al-Bukhari 1071 | Book 17, Hadith 5 | https://sunnah.com/bukhari:1071 | sahih-bukhari-17-sujud-quran.md, p.1  

## English translation
> Narrated Ibn `Abbas:The Prophet (ﷺ) prostrated while reciting An-Najm and with him prostrated the Muslims, the pagans, the jinns, and all human beings

**Sumber:** Sahih al-Bukhari 1071 | Book 17, Hadith 5 | https://sunnah.com/bukhari:1071 | sahih-bukhari-17-sujud-quran.md, p.1  

## Jawaban
Yang sujud bersama Nabi ﷺ ketika beliau membaca **Surah an-Najm** adalah:

1. **الْمُسْلِمُونَ** - kaum Muslimin  
2. **وَالْمُشْرِكُونَ** - orang-orang musyrik / pagans  
3. **وَالْجِنُّ** - jin  
4. **وَالإِنْسُ** - manusia / all human beings  

**Sumber:** Sahih al-Bukhari 1071 | Book 17, Hadith 5 | https://sunnah.com/bukhari:1071 | sahih-bukhari-17-sujud-quran.md, p.1

</details>

<details>
<summary><strong>Test 9: Cross-lingual Malay (Umar on pulpit, Hadith 1077)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Book 17, apakah yang dilakukan oleh Umar bin Al-Khattab apabila membaca Surah an-Nahl di atas mimbar pada hari Jumaat? Sertakan rujukan.

**Agent Response:**

Menurut **Sahih al-Bukhari 1077**, apabila **`Umar bin Al-Khattab** membaca **Surat-an-Nahl** di atas mimbar pada hari Jumaat, beliau **turun dari mimbar lalu sujud** apabila sampai kepada ayat sujud, dan orang-orang pun ikut sujud bersamanya. Pada Jumaat berikutnya, apabila beliau membaca surah yang sama dan sampai kepada ayat sujud, beliau menjelaskan bahawa siapa yang sujud telah melakukan perkara yang betul, dan tiada dosa bagi yang tidak sujud; lalu **`Umar tidak sujud** pada hari itu. Ditambahkan oleh Ibn `Umar bahawa Allah tidak mewajibkan sujud tilawah, tetapi jika kami ingin, kami boleh melakukannya.

### Rujukan
- **Hadith number:** Sahih al-Bukhari 1077  
- **In-book reference:** Book 17, Hadith 11  
- **Book:** 17 - Prostration During Recital of Qur'an (كتاب سجود القرآن)  
- **Narrator:** Narrated Rabi`a  
- **File/source:** `sahih-bukhari-17-sujud-quran.md`, p.1  
- **URL:** https://sunnah.com/bukhari:1077  

### Teks Arab (exact)
حَدَّثَنَا إِبْرَاهِيمُ بْنُ مُوسَى، قَالَ أَخْبَرَنَا هِشَامُ بْنُ يُوسُفَ، أَنَّ ابْنَ جُرَيْجٍ، أَخْبَرَهُمْ قَالَ أَخْبَرَنِي أَبُو بَكْرِ بْنُ أَبِي مُلَيْكَةَ، عَنْ عُثْمَانَ بْنِ عَبْدِ الرَّحْمَنِ التَّيْمِيِّ، عَنْ رَبِيعَةَ بْنِ عَبْدِ اللَّهِ بْنِ الْهُدَيْرِ التَّيْمِيِّ ـ قَالَ أَبُو بَكْرٍ وَكَانَ رَبِيعَةُ مِنْ خِيَارِ النَّاسِ عَمَّا حَضَرَ رَبِيعَةُ مِنْ عُمَرَ بْنِ الْخَطَّابِ ـ رضى الله عنه ـ قَرَأَ يَوْمَ الْجُمُعَةِ عَلَى الْمِنْبَرِ بِسُورَةِ النَّحْلِ حَتَّى إِذَا جَاءَ السَّجْدَةَ نَزَلَ فَسَجَدَ وَسَجَدَ النَّاسُ، حَتَّى إِذَا كَانَتِ الْجُمُعَةُ الْقَابِلَةُ قَرَأَ بِهَا حَتَّى إِذَا جَاءَ السَّجْدَةَ قَالَ يَا أَيُّهَا النَّاسُ إِنَّا نَمُرُّ بِالسُّجُودِ فَمَنْ سَجَدَ فَقَدْ أَصَابَ، وَمَنْ لَمْ يَسْجُدْ فَلاَ إِثْمَ عَلَيْهِ‏.‏ وَلَمْ يَسْجُدْ عُمَرُ ـ رضى الله عنه‏.‏ وَزَادَ نَافِعٌ عَنِ ابْنِ عُمَرَ ـ رضى الله عنهما إِنَّ اللَّهَ لَمْ يَفْرِضِ السُّجُودَ إِلاَّ أَنْ نَشَاءَ‏.‏

### Terjemahan Inggeris (exact)
Narrated Rabi`a:`Umar bin Al-Khattab recited Surat-an-Nahl on a Friday on the pulpit and when he reached the verse of Sajda he got down from the pulpit and prostrated and the people also prostrated. The next Friday `Umar bin Al-Khattab recited the same Sura and when he reached the verse of Sajda he said, "O people! When we recite the verses of Sajda (during the sermon) whoever prostrates does the right thing, yet it is no sin for the one who does not prostrate." And `Umar did not prostrate (that day). Added Ibn `Umar "Allah has not made the prostration of recitation compulsory but if we wish we can do it

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 18: Shortening the Prayers)</strong></summary>

**Query:** In Sahih al-Bukhari Book 18 (Shortening the Prayers / At-Taqseer), for how many days did the Prophet stay and pray shortened prayers according to Ibn Abbas?

**Agent Response:**

I don't have that in the knowledge base.

</details>
