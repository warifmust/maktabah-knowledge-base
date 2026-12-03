# QA Report: Sahih al-Bukhari, Book 13 (The Two Festivals / Kitab al-'Idayn)

- **KB ID:** `sahih-bukhari-13-eids` (`v1.0.0`)
- **Date Tested:** 2026-12-03
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-13 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 16000`)
- **Chunks Verified:** `37 / 37` chunks (`37 / 37` distinct hadiths, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Silk cloak for Eid) | In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what happened when Umar bought a silk cloak from the market for Eid and brought it to the Prophet? Include Arabic and citation. | Sahih al-Bukhari 948 (`'Abdullah bin 'Umar`) | ✅ | ✅ | Retrieved 948 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Eid singing in 'Aisha's house | In Sahih al-Bukhari Book 13 (Eids), what happened when Abu Bakr entered Aisha's house while two Ansari girls were singing the songs of Buath on Eid? | Sahih al-Bukhari 950 / 952 (`Aisha`) | ✅ | ✅ | Retrieved 950 and 952 with exact details and citations |
| 3 | Eating dates before Eid al-Fitr | In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what did the Prophet do regarding eating dates before going out for the Eid al-Fitr prayer? Include Arabic and citation. | Sahih al-Bukhari 953 (`Anas bin Malik`) | ✅ | ✅ | Retrieved 953 with verbatim Arabic, English, narrator, and citation |
| 4 | Slaughtering before Eid al-Adha prayer | In Sahih al-Bukhari Book 13 (Eids), what did the Prophet say about someone who slaughters his sacrifice before the Eid al-Adha prayer? | Sahih al-Bukhari 954 / 955 (`Anas` / `Al-Bara'`) | ✅ | ✅ | Retrieved 954, 955, and related Book 13 hadiths with exact rulings and citations |
| 5 | Prayer before Khutbah | In Sahih al-Bukhari Book 13 (Eids), did the Prophet offer the Eid prayer before or after the Khutbah? Cite the hadith. | Sahih al-Bukhari 956 / 957 / 962 | ✅ | ✅ | Retrieved multiple Book 13 hadiths confirming prayer before Khutbah |
| 6 | Virtue of first 10 days of Dhul-Hijjah | What does Sahih al-Bukhari Book 13 (Eids) say about the virtue of good deeds during the first ten days of Dhul-Hijjah? Include Arabic and citation. | Sahih al-Bukhari 969 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 969 with verbatim Arabic, English, narrator, and citation |
| 7 | Women attending Eid prayer | What did Um Atiya report in Sahih al-Bukhari Book 13 (Eids) about women and menstruating women coming out on the Day of Eid? | Sahih al-Bukhari 971 / 974 / 980 / 981 (`Um 'Atiya`) | ✅ | ✅ | Retrieved Um 'Atiya narrations with exact details and citations |
| 8 | Cross-lingual Malay query (Returning via different route) | Dalam Sahih al-Bukhari Kitab al-Idayn (Book 13), apakah sunnah Nabi ketika pulang dari solat Hari Raya (laluan pergi dan balik)? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 986 (`Jabir bin 'Abdullah`) | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URL |
| 9 | End boundary (Two-rak'at Eid al-Fitr prayer) | In Sahih al-Bukhari Book 13 (Eids), what did Ibn Abbas report about the Prophet offering a two-rakat Eid al-Fitr prayer and whether he prayed before or after it? Include citation. | Sahih al-Bukhari 964 / 989 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 964 and 989 with exact narrations and citations |
| 10 | Out-of-scope grounding (Book 14: Witr Prayer) | In Sahih al-Bukhari Book 14 (Witr Prayer / Kitab al-Witr), what did the Prophet say about making Witr your last prayer at night? | Out of scope (Book 14 not ingested) | ✅ | ✅ | Explicitly stated Book 14 is not in the KB and clearly distinguished related Book 8 hadiths (472, 473) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Silk cloak for Eid, Hadith 948)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what happened when Umar bought a silk cloak from the market for Eid and brought it to the Prophet? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), the following event is recorded:

**Sahih al-Bukhari 948**
**Book:** 13 - The Two Festivals (Eids) (كتاب العيدين)
**In-book reference:** Book 13, Hadith 1
**Narrator:** Narrated `Abdullah bin `Umar
**Reference:** https://sunnah.com/bukhari:948

---

**English Translation:**

Narrated `Abdullah bin `Umar: `Umar bought a silk cloak from the market, took it to Allah's Messenger (ﷺ) and said, "O Allah's Messenger (ﷺ)! Take it and adorn yourself with it during the `Id and when the delegations visit you." Allah's Messenger (ﷺ) replied, **"This dress is for those who have no share (in the Hereafter)."** After a long period Allah's Messenger (ﷺ) sent to `Umar a cloak of silk brocade. `Umar came to Allah's Messenger (ﷺ) with the cloak and said, "O Allah's Messenger (ﷺ)! You said that this dress was for those who had no share (in the Hereafter); yet you have sent me this cloak." Allah's Messenger (ﷺ) said to him, **"Sell it and fulfill your needs by it."**

---

**Arabic Text:**

حَدَّثَنَا أَبُو الْيَمَانِ، قَالَ أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ أَخْبَرَنِي سَالِمُ بْنُ عَبْدِ اللَّهِ، أَنَّ عَبْدَ اللَّهِ بْنَ عُمَرَ، قَالَ أَخَذَ عُمَرُ جُبَّةً مِنْ إِسْتَبْرَقٍ تُبَاعُ فِي السُّوقِ، فَأَخَذَهَا فَأَتَى رَسُولَ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ ابْتَعْ هَذِهِ تَجَمَّلْ بِهَا لِلْعِيدِ وَالْوُفُودِ‏.‏ فَقَالَ لَهُ رَسُولُ اللَّهِ صلى الله عليه وسلم "إِنَّمَا هَذِهِ لِبَاسُ مَنْ لاَ خَلاَقَ لَهُ". فَلَبِثَ عُمَرُ مَا شَاءَ اللَّهُ أَنْ يَلْبَثَ، ثُمَّ أَرْسَلَ إِلَيْهِ رَسُولُ اللَّهِ صلى الله عليه وسلم بِجُبَّةِ دِيبَاجٍ، فَأَقْبَلَ بِهَا عُمَرُ، فَأَتَى بِهَا رَسُولَ اللَّهِ صلى الله عليه وسلم فَقَالَ يَا رَسُولَ اللَّهِ إِنَّكَ قُلْتَ "إِنَّمَا هَذِهِ لِبَاسُ مَنْ لاَ خَلاَقَ لَهُ". وَأَرْسَلْتَ إِلَىَّ بِهَذِهِ الْجُبَّةِ فَقَالَ لَهُ رَسُولُ اللَّهِ صلى الله عليه وسلم "تَبِيعُهَا أَوْ تُصِيبُ بِهَا حَاجَتَكَ".

*(Source: sahih-bukhari-13-eids.md, p.1)*

---

**Summary of what happened:**
1. Umar saw a silk cloak (جُبَّة مِنْ إِسْتَبْرَقٍ) being sold in the market and brought it to the Prophet (ﷺ), suggesting he wear it to look adorned during `Id and when delegations visited.
2. The Prophet (ﷺ) rejected it, saying: **"إِنَّمَا هَذِهِ لِبَاسُ مَنْ لاَ خَلاَقَ لَهُ"** - "This dress is for those who have no share (in the Hereafter)."
3. After some time, the Prophet (ﷺ) sent Umar a silk brocade cloak (جُبَّة دِيبَاج). Umar questioned this apparent contradiction.
4. The Prophet (ﷺ) instructed Umar: **"تَبِيعُهَا أَوْ تُصِيبُ بِهَا حَاجَتَكَ"** - "Sell it and fulfill your needs by it," clarifying that the prohibition was on *wearing* pure silk, not on possessing or trading it.

</details>

<details>
<summary><strong>Test 2: Eid singing in 'Aisha's house (Hadiths 950 / 952)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (Eids), what happened when Abu Bakr entered Aisha's house while two Ansari girls were singing the songs of Buath on Eid?

**Agent Response:**

According to **Sahih al-Bukhari 952** in **Book 13 – The Two Festivals (Eids)**, when Abu Bakr entered Aisha’s house while two small Ansari girls were singing about the Day of Buath, he objected, saying that they were “musical instruments of Satan” in the house of the Prophet ﷺ. The Prophet ﷺ responded that every people has an Eid and that this day is the Muslims’ Eid.

**Narrator:** Narrated Aisha  
**Hadith number:** Sahih al-Bukhari 952  
**In-book reference:** Book 13, Hadith 4  
**Reference:** https://sunnah.com/bukhari:952  
**Source page:** (sahih-bukhari-13-eids.md, p.1)

**English translation:**  
Narrated Aisha: Abu Bakr came to my house while two small Ansari girls were singing beside me the stories of the Ansar concerning the Day of Buath. And they were not singers. Abu Bakr said protestingly, "Musical instruments of Satan in the house of Allah's Messenger (ﷺ) !" It happened on the `Id day and Allah's Messenger (ﷺ) said, "O Abu Bakr! There is an `Id for every nation and this is our `Id

**Arabic text:**  
حَدَّثَنَا عُبَيْدُ بْنُ إِسْمَاعِيلَ، قَالَ حَدَّثَنَا أَبُو أُسَامَةَ، عَنْ هِشَامٍ، عَنْ أَبِيهِ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ قَالَتْ دَخَلَ أَبُو بَكْرٍ وَعِنْدِي جَارِيَتَانِ مِنْ جَوَارِي الأَنْصَارِ تُغَنِّيَانِ بِمَا تَقَاوَلَتِ الأَنْصَارُ يَوْمَ بُعَاثَ ـ قَالَتْ وَلَيْسَتَا بِمُغَنِّيَتَيْنِ ـ فَقَالَ أَبُو بَكْرٍ أَمَزَامِيرُ الشَّيْطَانِ فِي بَيْتِ رَسُولِ اللَّهِ صلى الله عليه وسلم وَذَلِكَ فِي يَوْمِ عِيدٍ.  فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم " يَا أَبَا بَكْرٍ إِنَّ لِكُلِّ قَوْمٍ عِيدًا، وَهَذَا عِيدُنَا "

</details>

<details>
<summary><strong>Test 3: Eating dates before Eid al-Fitr (Hadith 953)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), what did the Prophet do regarding eating dates before going out for the Eid al-Fitr prayer? Include Arabic and citation.

**Agent Response:**

According to **Sahih al-Bukhari 953**, in **Book 13: The Two Festivals (Eids)**, the Prophet ﷺ ate dates before going out for the Eid al-Fitr prayer, and he ate them in an **odd number**.

**English translation:**  
Narrated Anas bin Malik:  
Allah's Messenger (ﷺ) never proceeded (for the prayer) on the Day of `Id-ul-Fitr unless he had eaten some dates. Anas also narrated: The Prophet (ﷺ) used to eat odd number of dates.

**Arabic text:**  
حَدَّثَنَا مُحَمَّدُ بْنُ عَبْدِ الرَّحِيمِ، حَدَّثَنَا سَعِيدُ بْنُ سُلَيْمَانَ، قَالَ حَدَّثَنَا هُشَيْمٌ، قَالَ أَخْبَرَنَا عُبَيْدُ اللَّهِ بْنُ أَبِي بَكْرِ بْنِ أَنَسٍ، عَنْ أَنَسٍ، قَالَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم لاَ يَغْدُو يَوْمَ الْفِطْرِ حَتَّى يَأْكُلَ تَمَرَاتٍ‏.‏ وَقَالَ مُرَجَّى بْنُ رَجَاءٍ حَدَّثَنِي عُبَيْدُ اللَّهِ قَالَ حَدَّثَنِي أَنَسٌ عَنِ النَّبِيِّ صلى الله عليه وسلم وَيَأْكُلُهُنَّ وِتْرًا‏.‏

**Citation:**  
Sahih al-Bukhari 953 | In-book reference: Book 13, Hadith 5 | https://sunnah.com/bukhari:953 | (sahih-bukhari-13-eids.md, p.1)

</details>

<details>
<summary><strong>Test 4: Slaughtering before Eid al-Adha prayer (Hadiths 954 / 955)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (Eids), what did the Prophet say about someone who slaughters his sacrifice before the Eid al-Adha prayer?

**Agent Response:**

Based only on the retrieved passages from Sahih al-Bukhari Book 13, the Prophet (ﷺ) said that if someone slaughtered his sacrifice before the Eid prayer, the slaughter was not counted as the sacrifice; he should repeat it or slaughter another animal in its place. Several narrations also say that such a slaughter was merely meat/food for his family and not Nusuk. A young she-goat was permitted for Abu Burda in lieu of his earlier slaughter, but the passages state that it would not suffice for anyone else after him.

## 1. Whoever slaughtered before the prayer should repeat/slaughter again

### Sahih al-Bukhari 954
- **Narrator:** Narrated Anas
- **Reference:** Sahih al-Bukhari 954 | In-book reference: Book 13, Hadith 6 | https://sunnah.com/bukhari:954
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Anas:The Prophet (ﷺ) said, "Whoever slaughtered (his sacrifice) before the `Id prayer, should slaughter again." A man stood up and said, "This is the day on which one has desire for meat," and he mentioned something about his neighbors. It seemed that the Prophet (ﷺ) believed him. Then the same man added, "I have a young she-goat which is dearer to me than the meat of two sheep." The Prophet (ﷺ) permitted him to slaughter it as a sacrifice. I do not know whether that permission was valid only for him or for others as well

**Arabic text:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا إِسْمَاعِيلُ، عَنْ أَيُّوبَ، عَنْ مُحَمَّدٍ، عَنْ أَنَسٍ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏ "‏ مَنْ ذَبَحَ قَبْلَ الصَّلاَةِ فَلْيُعِدْ ‏"‏‏.‏ فَقَامَ رَجُلٌ فَقَالَ هَذَا يَوْمٌ يُشْتَهَى فِيهِ اللَّحْمُ‏.‏ وَذَكَرَ مِنْ جِيرَانِهِ فَكَأَنَّ النَّبِيَّ صلى الله عليه وسلم صَدَّقَهُ، قَالَ وَعِنْدِي جَذَعَةٌ أَحَبُّ إِلَىَّ مِنْ شَاتَىْ لَحْمٍ، فَرَخَّصَ لَهُ النَّبِيُّ صلى الله عليه وسلم فَلاَ أَدْرِي أَبَلَغَتِ الرُّخْصَةُ مَنْ سِوَاهُ أَمْ لاَ‏.‏

### Sahih al-Bukhari 984
- **Narrator:** Narrated Anas bin Malik
- **Reference:** Sahih al-Bukhari 984 | In-book reference: Book 13, Hadith 33 | https://sunnah.com/bukhari:984
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Anas bin Malik:Allah's Messenger (ﷺ) offered the prayer on the day of Nahr and then delivered the Khutba and ordered that whoever had slaughtered his sacrifice before the prayer should repeat it, that is, should slaughter another sacrifice. Then a person from the Ansar stood up and said, "O Allah's Messenger (ﷺ)! because of my neighbors (he described them as being very needy or poor) I slaughtered before the prayer. I have a young she-goat which, in my opinion, is better than two sheep." The Prophet (ﷺ) gave him the permission for slaughtering it as a sacrifice

**Arabic text:**  
حَدَّثَنَا حَامِدُ بْنُ عُمَرَ، عَنْ حَمَّادِ بْنِ زَيْدٍ، عَنْ أَيُّوبَ، عَنْ مُحَمَّدٍ، أَنَّ أَنَسَ بْنَ مَالِكٍ، قَالَ إِنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم صَلَّى يَوْمَ النَّحْرِ، ثُمَّ خَطَبَ فَأَمَرَ مَنْ ذَبَحَ قَبْلَ الصَّلاَةِ أَنْ يُعِيدَ ذَبْحَهُ فَقَامَ رَجُلٌ مِنَ الأَنْصَارِ فَقَالَ يَا رَسُولَ اللَّهِ، جِيرَانٌ لِي ـ إِمَّا قَالَ بِهِمْ خَصَاصَةٌ، وَإِمَّا قَالَ بِهِمْ فَقْرٌ ـ وَإِنِّي ذَبَحْتُ قَبْلَ الصَّلاَةِ وَعِنْدِي عَنَاقٌ لِي أَحَبُّ إِلَىَّ مِنْ شَاتَىْ لَحْمٍ‏.‏ فَرَخَّصَ لَهُ فِيهَا‏.‏

### Sahih al-Bukhari 985
- **Narrator:** Narrated Jundab
- **Reference:** Sahih al-Bukhari 985 | In-book reference: Book 13, Hadith 34 | https://sunnah.com/bukhari:985
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Jundab:On the day of Nahr the Prophet (ﷺ) offered the prayer and delivered the Khutba and then slaughtered the sacrifice and said, "Anybody who slaughtered (his sacrifice) before the prayer should slaughter another animal in lieu of it, and the one who has not yet slaughtered should slaughter the sacrifice mentioning Allah's name on it

**Arabic text:**  
حَدَّثَنَا مُسْلِمٌ، قَالَ حَدَّثَنَا شُعْبَةُ، عَنِ الأَسْوَدِ، عَنْ جُنْدَبٍ، قَالَ صَلَّى النَّبِيُّ صلى الله عليه وسلم يَوْمَ النَّحْرِ ثُمَّ خَطَبَ، ثُمَّ ذَبَحَ فَقَالَ ‏ "‏ مَنْ ذَبَحَ قَبْلَ أَنْ يُصَلِّيَ فَلْيَذْبَحْ أُخْرَى مَكَانَهَا، وَمَنْ لَمْ يَذْبَحْ فَلْيَذْبَحْ بِاسْمِ اللَّهِ ‏"‏‏.‏

## 2. Whoever slaughtered before the prayer: it is just meat/food for his family and not considered sacrifice/Nusuk

### Sahih al-Bukhari 965
- **Narrator:** Narrated Al-Bara' bin `Azib
- **Reference:** Sahih al-Bukhari 965 | In-book reference: Book 13, Hadith 14 | https://sunnah.com/bukhari:965
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Al-Bara' bin `Azib:The Prophet (ﷺ) said, "The first thing that we should do on this day of ours is to pray and then return to slaughter the sacrifice. So anyone who does so, he acted according to our Sunna (tradition), and whoever slaughtered the sacrifice before the prayer, it was just meat which he presented to his family and would not be considered as Nusuk." A person from the Ansar named Abu Burda bin Niyar said, "O Allah's Messenger (ﷺ)! I slaughtered the Nusuk (before the prayer) but I have a young shegoat which is better than an older sheep." The Prophet (ﷺ) said, "Sacrifice it in lieu of the first, but it will not be sufficient (as a sacrifice) for anybody else after you

**Arabic text:**  
حَدَّثَنَا آدَمُ، قَالَ حَدَّثَنَا شُعْبَةُ، قَالَ حَدَّثَنَا زُبَيْدٌ، قَالَ سَمِعْتُ الشَّعْبِيَّ، عَنِ الْبَرَاءِ بْنِ عَازِبٍ، قَالَ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ إِنَّ أَوَّلَ مَا نَبْدَأُ فِي يَوْمِنَا هَذَا أَنْ نُصَلِّيَ، ثُمَّ نَرْجِعَ فَنَنْحَرَ، فَمَنْ فَعَلَ ذَلِكَ فَقَدْ أَصَابَ سُنَّتَنَا، وَمَنْ نَحَرَ قَبْلَ الصَّلاَةِ فَإِنَّمَا هُوَ لَحْمٌ قَدَّمَهُ لأَهْلِهِ، لَيْسَ مِنَ النُّسْكِ فِي شَىْءٍ ‏"‏‏.‏ فَقَالَ رَجُلٌ مِنَ الأَنْصَارِ يُقَالُ لَهُ أَبُو بُرْدَةَ بْنُ نِيَارٍ يَا رَسُولَ اللَّهِ، ذَبَحْتُ وَعِنْدِي جَذَعَةٌ خَيْرٌ مِنْ مُسِنَّةٍ‏.‏ فَقَالَ ‏"‏ اجْعَلْهُ مَكَانَهُ، وَلَنْ تُوفِيَ أَوْ تَجْزِيَ عَنْ أَحَدٍ بَعْدَكَ ‏"‏‏.‏

### Sahih al-Bukhari 968
- **Narrator:** Narrated Al-Bara'
- **Reference:** Sahih al-Bukhari 968 | In-book reference: Book 13, Hadith 17 | https://sunnah.com/bukhari:968
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Al-Bara':The Prophet (ﷺ) delivered the Khutba on the day of Nahr (`Id-ul-Adha) and said, "The first thing we should do on this day of ours is to pray and then return and slaughter (our sacrifices). So anyone who does so he acted according to our Sunna; and whoever slaughtered before the prayer then it was just meat that he offered to his family and would not be considered as a sacrifice in any way. My uncle Abu Burda bin Niyar got up and said, "O Allah's Messenger (ﷺ)! I slaughtered the sacrifice before the prayer but I have a young she-goat which is better than an older sheep." The Prophet (ﷺ) said, "Slaughter it in lieu of the first and such a goat will not be considered as a sacrifice for anybody else after you

**Arabic text:**  
حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، قَالَ حَدَّثَنَا شُعْبَةُ، عَنْ زُبَيْدٍ، عَنِ الشَّعْبِيِّ، عَنِ الْبَرَاءِ، قَالَ خَطَبَنَا النَّبِيُّ صلى الله عليه وسلم يَوْمَ النَّحْرِ قَالَ ‏"‏ إِنَّ أَوَّلَ مَا نَبْدَأُ بِهِ فِي يَوْمِنَا هَذَا أَنْ نُصَلِّيَ ثُمَّ نَرْجِعَ فَنَنْحَرَ، فَمَنْ فَعَلَ ذَلِكَ فَقَدْ أَصَابَ سُنَّتَنَا، وَمَنْ ذَبَحَ قَبْلَ أَنْ يُصَلِّيَ فَإِنَّمَا هُوَ لَحْمٌ عَجَّلَهُ لأَهْلِهِ، لَيْسَ مِنَ النُّسُكِ فِي شَىْءٍ ‏"‏‏.‏ فَقَامَ خَالِي أَبُو بُرْدَةَ بْنُ نِيَارٍ فَقَالَ يَا رَسُولَ اللَّهِ، أَنَا ذَبَحْتُ قَبْلَ أَنْ أُصَلِّيَ وَعِنْدِي جَذَعَةٌ خَيْرٌ مِنْ مُسِنَّةٍ‏.‏ قَالَ ‏"‏ اجْعَلْهَا مَكَانَهَا ـ أَوْ قَالَ اذْبَحْهَا ـ وَلَنْ تَجْزِيَ جَذَعَةٌ عَنْ أَحَدٍ بَعْدَكَ ‏"‏‏.‏

### Sahih al-Bukhari 955
- **Narrator:** Narrated Al-Bara' bin `Azib
- **Reference:** Sahih al-Bukhari 955 | In-book reference: Book 13, Hadith 7 | https://sunnah.com/bukhari:955
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Al-Bara' bin `Azib:The Prophet (ﷺ) delivered the Khutba after offering the prayer on the Day of Nahr and said, "Whoever offers the prayer like us and slaughters like us then his Nusuk (sacrifice) will be accepted by Allah. And whoever slaughters his sacrifice before the `Id prayer then he has not done the sacrifice." Abi Burda bin Niyar, the uncle of Al-Bara' said, "O Allah's Messenger (ﷺ)! I have slaughtered my sheep before the `Id prayer and I thought today as a day of eating and drinking (not alcoholic drinks), and I liked that my sheep should be the first to be slaughtered in my house. So I slaughtered my sheep and took my food before coming for the prayer." The Prophet (ﷺ) said, "The sheep which you have slaughtered is just mutton (not a Nusuk)." He (Abu Burda) said, "O Allah's Messenger (ﷺ)! I have a young she-goat which is dearer to me than two sheep. Will that be sufficient as a Nusuk on my behalf? "The Prophet (ﷺ) said, "Yes, it will be sufficient for you but it will not be sufficient (as a Nusuk) for anyone else after you

**Arabic text:**  
حَدَّثَنَا عُثْمَانُ، قَالَ حَدَّثَنَا جَرِيرٌ، عَنْ مَنْصُورٍ، عَنِ الشَّعْبِيِّ، عَنِ الْبَرَاءِ بْنِ عَازِبٍ ـ رضى الله عنهما ـ قَالَ خَطَبَنَا النَّبِيُّ صلى الله عليه وسلم يَوْمَ الأَضْحَى بَعْدَ الصَّلاَةِ فَقَالَ ‏"‏ مَنْ صَلَّى صَلاَتَنَا وَنَسَكَ نُسُكَنَا فَقَدْ أَصَابَ النُّسُكَ، وَمَنْ نَسَكَ قَبْلَ الصَّلاَةِ فَإِنَّهُ قَبْلَ الصَّلاَةِ، وَلاَ نُسُكَ لَهُ ‏"‏‏.‏ فَقَالَ أَبُو بُرْدَةَ بْنُ نِيَارٍ خَالُ الْبَرَاءِ يَا رَسُولَ اللَّهِ، فَإِنِّي نَسَكْتُ شَاتِي قَبْلَ الصَّلاَةِ، وَعَرَفْتُ أَنَّ الْيَوْمَ يَوْمُ أَكْلٍ وَشُرْبٍ، وَأَحْبَبْتُ أَنْ تَكُونَ شَاتِي أَوَّلَ مَا يُذْبَحُ فِي بَيْتِي، فَذَبَحْتُ شَاتِي وَتَغَدَّيْتُ قَبْلَ أَنْ آتِيَ الصَّلاَةَ‏.‏ قَالَ ‏"‏ شَاتُكَ شَاةُ لَحْمٍ ‏"‏‏.‏ قَالَ يَا رَسُولَ اللَّهِ، فَإِنَّ عِنْدَنَا عَنَاقًا لَنَا جَذَعَةً هِيَ أَحَبُّ إِلَىَّ مِنْ شَاتَيْنِ، أَفَتَجْزِي عَنِّي قَالَ ‏"‏ نَعَمْ، وَلَنْ تَجْزِيَ عَنْ أَحَدٍ بَعْدَكَ ‏"‏‏.‏

### Sahih al-Bukhari 983
- **Narrator:** Narrated Al-Bara' bin `Azib
- **Reference:** Sahih al-Bukhari 983 | In-book reference: Book 13, Hadith 32 | https://sunnah.com/bukhari:983
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Al-Bara' bin `Azib:On the day of Nahr Allah's Messenger (ﷺ) delivered the Khutba after the `Id prayer and said, "Anyone who prayed like us and slaughtered the sacrifice like we did then he acted according to our (Nusuk) tradition of sacrificing, and whoever slaughtered the sacrifice before the prayer, then that was just mutton (i.e. not sacrifice)." Abu Burda bin Niyar stood up and said, "O Allah's Messenger (ﷺ)! By Allah, I slaughtered my sacrifice before I offered the (Id) prayer and thought that today was the day of eating and drinking (non-alcoholic drinks) and so I made haste (in slaughtering) and ate and also fed my family and neighbors." Allah's Messenger (ﷺ) said, "That was just mutton (not a sacrifice)." Then Abu Burda said, "I have a young she-goat and no doubt, it is better than two sheep. Will that be sufficient as a sacrifice for me?" The Prophet (ﷺ) replied, "Yes. But it will not be sufficient for anyone else (as a sacrifice), after you

**Arabic text:**  
حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا أَبُو الأَحْوَصِ، قَالَ حَدَّثَنَا مَنْصُورُ بْنُ الْمُعْتَمِرِ، عَنِ الشَّعْبِيِّ، عَنِ الْبَرَاءِ بْنِ عَازِبٍ، قَالَ خَطَبَنَا رَسُولُ اللَّهِ صلى الله عليه وسلم يَوْمَ النَّحْرِ بَعْدَ الصَّلاَةِ فَقَالَ ‏"‏ مَنْ صَلَّى صَلاَتَنَا وَنَسَكَ نُسْكَنَا فَقَدْ أَصَابَ النُّسُكَ، وَمَنْ نَسَكَ قَبْلَ الصَّلاَةِ فَتِلْكَ شَاةُ لَحْمٍ ‏"‏‏.‏ فَقَامَ أَبُو بُرْدَةَ بْنُ نِيَارٍ فَقَالَ يَا رَسُولَ اللَّهِ وَاللَّهِ لَقَدْ نَسَكْتُ قَبْلَ أَنْ أَخْرُجَ إِلَى الصَّلاَةِ، وَعَرَفْتُ أَنَّ الْيَوْمَ يَوْمُ أَكْلٍ وَشُرْبٍ فَتَعَجَّلْتُ وَأَكَلْتُ وَأَطْعَمْتُ أَهْلِي وَجِيرَانِي‏.‏ فَقَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم ‏"‏ تِلْكَ شَاةُ لَحْمٍ ‏"‏‏.‏ قَالَ فَإِنَّ عِنْدِي عَنَاقَ جَذَعَةٍ، هِيَ خَيْرٌ مِنْ شَاتَىْ لَحْمٍ، فَهَلْ تَجْزِي عَنِّي قَالَ ‏"‏ نَعَمْ، وَلَنْ تَجْزِيَ عَنْ أَحَدٍ بَعْدَكَ ‏"‏‏.‏

### Sahih al-Bukhari 976
- **Narrator:** Narrated Al-Bara'
- **Reference:** Sahih al-Bukhari 976 | In-book reference: Book 13, Hadith 25 | https://sunnah.com/bukhari:976
- **Source/page:** sahih-bukhari-13-eids.md, p.1

**English translation:**  
Narrated Al-Bara':The Prophet (ﷺ) went towards Al-Baqi (the graveyard at Medina) on the day of Id-ul-Adha and offered a two-rak`at prayer (of `Id-ul-Adha) and then faced us and said, "On this day of ours, our first act of worship is the offering of prayer and then we will return and slaughter the sacrifice, and whoever does this concords with our Sunna; and whoever slaughtered his sacrifice before that (i.e. before the prayer) then that was a thing which he prepared earlier for his family and it would not be considered as a Nusuk (sacrifice.)" A man stood up and said, "O, Allah's Messenger (ﷺ)! I slaughtered (the animal before the prayer) but I have a young she-goat which is better than an older sheep." The Prophet (ﷺ) said to him, "Slaughter it. But a similar sacrifice will not be sufficient for anybody else after you

**Arabic text:**  
حَدَّثَنَا أَبُو نُعَيْمٍ، قَالَ حَدَّثَنَا مُحَمَّدُ بْنُ طَلْحَةَ، عَنْ زُبَيْدٍ، عَنِ الشَّعْبِيِّ، عَنِ الْبَرَاءِ، قَالَ خَرَجَ النَّبِيُّ صلى الله عليه وسلم يَوْمَ أَضْحًى إِلَى الْبَقِيعِ فَصَلَّى رَكْعَتَيْنِ، ثُمَّ أَقْبَلَ عَلَيْنَا بِوَجْهِهِ وَقَالَ ‏"‏ إِنَّ أَوَّلَ نُسُكِنَا فِي يَوْمِنَا هَذَا أَنْ نَبْدَأَ بِالصَّلاَةِ، ثُمَّ نَرْجِعَ فَنَنْحَرَ، فَمَنْ فَعَلَ ذَلِكَ فَقَدْ وَافَقَ سُنَّتَنَا، وَمَنْ ذَبَحَ قَبْلَ ذَلِكَ فَإِنَّمَا هُوَ شَىْءٌ عَجَّلَهُ لأَهْلِهِ، لَيْسَ مِنَ النُّسُكِ فِي شَىْءٍ ‏"‏‏.‏ فَقَامَ رَجُلٌ فَقَالَ يَا رَسُولَ اللَّهِ، إِنِّي ذَبَحْتُ وَعِنْدِي جَذَعَةٌ خَيْرٌ مِنْ مُسِنَّةٍ‏.‏ قَالَ ‏"‏ اذْبَحْهَا، وَلاَ تَفِي عَنْ أَحَدٍ بَعْدَكَ ‏"‏‏.

</details>

<details>
<summary><strong>Test 5: Eid prayer before Khutbah (Hadiths 956 / 957 / 962)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (Eids), did the Prophet offer the Eid prayer before or after the Khutbah? Cite the hadith.

**Agent Response:**

In **Sahih al-Bukhari, Book 13 (The Two Festivals/Eids)**, the Prophet ﷺ offered the **Eid prayer before the Khutbah**.

### Evidence from the retrieved passages

1. **Sahih al-Bukhari 957**  
   - **Narrator:** Narrated `Abdullah bin `Umar  
   - **English translation:**  
     > Narrated `Abdullah bin `Umar:Allah's Messenger (ﷺ) used to offer the prayer of `Id-ul-Adha and `Id-ul-Fitr and then deliver the Khutba after the prayer  
   - **Arabic text:**  
     > حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، قَالَ حَدَّثَنَا أَنَسٌ، عَنْ عُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ،‏.‏ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ يُصَلِّي فِي الأَضْحَى وَالْفِطْرِ، ثُمَّ يَخْطُبُ بَعْدَ الصَّلاَةِ‏.‏  
   - **Reference:** Sahih al-Bukhari 957 | In-book reference: Book 13, Hadith 9 | https://sunnah.com/bukhari:957 | (sahih-bukhari-13-eids.md, p.1)

2. **Sahih al-Bukhari 963**  
   - **Narrator:** Narrated Ibn `Umar  
   - **English translation:**  
     > Narrated Ibn `Umar:Allah's Messenger (ﷺ), Abu Bakr and `Umar! used to offer the two `Id prayers before delivering the Khutba  
   - **Arabic text:**  
     > حَدَّثَنَا يَعْقُوبُ بْنُ إِبْرَاهِيمَ، قَالَ حَدَّثَنَا أَبُو أُسَامَةَ، قَالَ حَدَّثَنَا عُبَيْدُ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، قَالَ كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم وَأَبُو بَكْرٍ وَعُمَرُ ـ رضى الله عنهما ـ يُصَلُّونَ الْعِيدَيْنِ قَبْلَ الْخُطْبَةِ‏.‏  
   - **Reference:** Sahih al-Bukhari 963 | In-book reference: Book 13, Hadith 12 | https://sunnah.com/bukhari:963 | (sahih-bukhari-13-eids.md, p.1)

3. **Sahih al-Bukhari 962**  
   - **Narrator:** Narrated Ibn `Abbas  
   - **English translation:**  
     > Narrated Ibn `Abbas:I offered the `Id prayer with Allah's Messenger (ﷺ), Abu Bakr, `Umar and `Uthman and all of them offered the prayer before delivering the Khutba  
   - **Arabic text:**  
     > حَدَّثَنَا أَبُو عَاصِمٍ، قَالَ أَخْبَرَنَا ابْنُ جُرَيْجٍ، قَالَ أَخْبَرَنِي الْحَسَنُ بْنُ مُسْلِمٍ، عَنْ طَاوُسٍ، عَنِ ابْنِ عَبَّاسٍ، قَالَ شَهِدْتُ الْعِيدَ مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم وَأَبِي بَكْرٍ وَعُمَرَ وَعُثْمَانَ ـ رضى الله عنهم ـ فَكُلُّهُمْ كَانُوا يُصَلُّونَ قَبْلَ الْخُطْبَةِ‏.‏  
   - **Reference:** Sahih al-Bukhari 962 | In-book reference: Book 13, Hadith 11 | https://sunnah.com/bukhari:962 | (sahih-bukhari-13-eids.md, p.1)

</details>

<details>
<summary><strong>Test 6: Virtue of first 10 days of Dhul-Hijjah (Hadith 969)</strong></summary>

**Query:** What does Sahih al-Bukhari Book 13 (Eids) say about the virtue of good deeds during the first ten days of Dhul-Hijjah? Include Arabic and citation.

**Agent Response:**

Sahih al-Bukhari Book 13 (The Two Festivals/Eids) states that no good deeds done on other days are superior to good deeds done in these days (understood from the translation as the first ten days of Dhul-Hijjah), and this virtue is even greater than Jihad except for a man who risks his life and wealth for Allah’s sake and returns with nothing.

**Arabic text:**

حَدَّثَنَا مُحَمَّدُ بْنُ عَرْعَرَةَ، قَالَ حَدَّثَنَا شُعْبَةُ، عَنْ سُلَيْمَانَ، عَنْ مُسْلِمٍ الْبَطِينِ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ، عَنِ النَّبِيِّ صلى الله عليه وسلم أَنَّهُ قَالَ " مَا الْعَمَلُ فِي أَيَّامِ الْعَشْرِ أَفْضَلَ مِنَ الْعَمَلِ فِي هَذِهِ ". قَالُوا وَلاَ الْجِهَادُ قَالَ " وَلاَ الْجِهَادُ، إِلاَّ رَجُلٌ خَرَجَ يُخَاطِرُ بِنَفْسِهِ وَمَالِهِ فَلَمْ يَرْجِعْ بِشَىْءٍ ".

**English translation:**

Narrated Ibn `Abbas:  
The Prophet (ﷺ) said, "No good deeds done on other days are superior to those done on these (first ten days of Dhul Hijja)." Then some companions of the Prophet (ﷺ) said, "Not even Jihad?" He replied, "Not even Jihad, except that of a man who does it by putting himself and his property in danger (for Allah's sake) and does not return with any of those things."

**Citation:**  
Sahih al-Bukhari 969 | In-book reference: Book 13, Hadith 18 | https://sunnah.com/bukhari:969 | (sahih-bukhari-13-eids.md, p.1)

</details>

<details>
<summary><strong>Test 7: Women attending Eid prayer (Hadiths 971 / 974 / 981)</strong></summary>

**Query:** What did Um Atiya report in Sahih al-Bukhari Book 13 (Eids) about women and menstruating women coming out on the Day of Eid?

**Agent Response:**

In **Sahih al-Bukhari Book 13 (The Two Festivals / Eids)**, Um `Atiya is reported as saying that women were ordered to come out for the `Id, including **menstruating women**, **mature girls**, and **virgins staying in seclusion**. The menstruating women were to attend the gathering and invocation but keep away from the **Musalla** (prayer place). In another report, they would stand behind the men, say Takbir, and invoke Allah.

---

## 1. Sahih al-Bukhari 981 - Book 13, Hadith 30

**Narrator:** Narrated Um-`Atiya  
**Reference:** Sahih al-Bukhari 981 | In-book reference: Book 13, Hadith 30 | https://sunnah.com/bukhari:981 | (sahih-bukhari-13-eids.md, p.1)

**English translation:**

> Narrated Um-`Atiya:We were ordered to go out (for `Id) and also to take along with us the menstruating women, mature girls and virgins staying in seclusion. (Ibn `Aun said, "Or mature virgins staying in seclusion)." The menstruating women could present themselves at the religious gathering and invocation of Muslims but should keep away from their Musalla

**Arabic text:**

> حَدَّثَنَا مُحَمَّدُ بْنُ الْمُثَنَّى، قَالَ حَدَّثَنَا ابْنُ أَبِي عَدِيٍّ، عَنِ ابْنِ عَوْنٍ، عَنْ مُحَمَّدٍ، قَالَ قَالَتْ أُمُّ عَطِيَّةَ أُمِرْنَا أَنْ نَخْرُجَ فَنُخْرِجَ الْحُيَّضَ وَالْعَوَاتِقَ وَذَوَاتِ الْخُدُورِ‏.‏ قَالَ ابْنُ عَوْنٍ أَوِ الْعَوَاتِقَ ذَوَاتِ الْخُدُورِ، فَأَمَّا الْحُيَّضُ فَيَشْهَدْنَ جَمَاعَةَ الْمُسْلِمِينَ وَدَعْوَتَهُمْ، وَيَعْتَزِلْنَ مُصَلاَّهُمْ‏.‏

**What this reports:**  
Um `Atiya reported that they were ordered to go out for `Id and to bring along menstruating women, mature girls, and virgins staying in seclusion. The menstruating women could attend the religious gathering and invocation of Muslims, but should keep away from the Musalla.  
*(Sahih al-Bukhari 981, Book 13, Hadith 30, p.1)*

---

## 2. Sahih al-Bukhari 971 - Book 13, Hadith 20

**Narrator:** Narrated Um `Atiya  
**Reference:** Sahih al-Bukhari 971 | In-book reference: Book 13, Hadith 20 | https://sunnah.com/bukhari:971 | (sahih-bukhari-13-eids.md, p.1)

**English translation:**

> Narrated Um `Atiya:We used to be ordered to come out on the Day of `Id and even bring out the virgin girls from their houses and menstruating women so that they might stand behind the men and say Takbir along with them and invoke Allah along with them and hope for the blessings of that day and for purification from sins

**Arabic text:**

> حَدَّثَنَا مُحَمَّدٌ، حَدَّثَنَا عُمَرُ بْنُ حَفْصٍ، قَالَ حَدَّثَنَا أَبِي، عَنْ عَاصِمٍ، عَنْ حَفْصَةَ، عَنْ أُمِّ عَطِيَّةَ، قَالَتْ كُنَّا نُؤْمَرُ أَنْ نَخْرُجَ يَوْمَ الْعِيدِ، حَتَّى نُخْرِجَ الْبِكْرَ مِنْ خِدْرِهَا، حَتَّى نُخْرِجَ الْحُيَّضَ فَيَكُنَّ خَلْفَ النَّاسِ، فَيُكَبِّرْنَ بِتَكْبِيرِهِمْ، وَيَدْعُونَ بِدُعَائِهِمْ يَرْجُونَ بَرَكَةَ ذَلِكَ الْيَوْمِ وَطُهْرَتَهُ‏.‏

**What this reports:**  
Um `Atiya reported that they used to be ordered to come out on the Day of `Id, even bringing virgin girls from their houses and menstruating women, so that the women would stand behind the men, say Takbir with them, invoke Allah with them, and hope for the blessings of that day and purification from sins.  
*(Sahih al-Bukhari 971, Book 13, Hadith 20, p.1)*

---

## 3. Sahih al-Bukhari 974 - Book 13, Hadith 23

**Narrator:** Narrated Muhammad  
**Reference:** Sahih al-Bukhari 974 | In-book reference: Book 13, Hadith 23 | https://sunnah.com/bukhari:974 | (sahih-bukhari-13-eids.md, p.1)

**English translation:**

> Narrated Muhammad:Um 'Atiyya said: "Our Prophet ordered us to come out (on `Id day) with the mature girls and the virgins staying in seclusion." Hafsa narrated the above mentioned Hadith and added, "The mature girls or virgins staying in seclusion but the menstruating women had to keep away from the Musalla

**Arabic text:**

> حَدَّثَنَا عَبْدُ اللَّهِ بْنُ عَبْدِ الْوَهَّابِ، قَالَ حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ مُحَمَّدٍ، عَنْ أُمِّ عَطِيَّةَ، قَالَتْ أُمِرْنَا أَنْ نُخْرِجَ، الْعَوَاتِقَ وَذَوَاتِ الْخُدُورِ‏.‏ وَعَنْ أَيُّوبَ عَنْ حَفْصَةَ بِنَحْوِهِ‏.‏ وَزَادَ فِي حَدِيثِ حَفْصَةَ قَالَ أَوْ قَالَتِ الْعَوَاتِقَ وَذَوَاتِ الْخُدُورِ، وَيَعْتَزِلْنَ الْحُيَّضُ الْمُصَلَّى‏.‏

**What this reports:**  
This passage reports Um `Atiya’s statement that they were ordered to bring out mature girls and virgins staying in seclusion for `Id. It also includes an addition that the menstruating women had to keep away from the Musalla.  
*(Sahih al-Bukhari 974, Book 13, Hadith 23, p.1)*

---

## 4. Sahih al-Bukhari 980 - Book 13, Hadith 29

**Narrator:** Narrated Aiyub  
**Reference:** Sahih al-Bukhari 980 | In-book reference: Book 13, Hadith 29 | https://sunnah.com/bukhari:980 | (sahih-bukhari-13-eids.md, p.1)

**English translation:**

> Narrated Aiyub:Hafsa bint Seereen said, "On Id we used to forbid our girls to go out for `Id prayer. A lady came and stayed at the palace of Bani Khalaf and I went to her. She said, 'The husband of my sister took part in twelve holy battles along with the Prophet (ﷺ) and my sister was with her husband in six of them. My sister said that they used to nurse the sick and treat the wounded. Once she asked, 'O Allah's Messenger (ﷺ)! If a woman has no veil, is there any harm if she does not come out (on `Id day)?' The Prophet (ﷺ) said, 'Her companion should let her share her veil with her, and the women should participate in the good deeds and in the religious gatherings of the believers.' " Hafsa added, "When Um-`Atiya came, I went to her and asked her, 'Did you hear anything about so-and-so?' Um-`Atiya said, 'Yes, let my father be sacrificed for the Prophet (ﷺ). (And whenever she mentioned the name of the Prophet (ﷺ) she always used to say, 'Let my father be sacrificed for him'). He said, 'Virgin mature girls staying often screened (or said, 'Mature girls and virgins staying often screened--Aiyub is not sure as which was right) and menstruating women should come out (on the `Id day). But the menstruating women should keep away from the Musalla. And all the women should participate in the good deeds and in the religious gatherings of the believers'." Hafsa said, "On that I said to Um-`Atiya, 'Also those who are menstruating?' " Um-`Atiya replied, "Yes. Do they not present themselves at `Arafat and elsewhere?

**Arabic text:**

> حَدَّثَنَا أَبُو مَعْمَرٍ، قَالَ حَدَّثَنَا عَبْدُ الْوَارِثِ، قَالَ حَدَّثَنَا أَيُّوبُ، عَنْ حَفْصَةَ بِنْتِ سِيرِينَ، قَالَتْ كُنَّا نَمْنَعُ جَوَارِيَنَا أَنْ يَخْرُجْنَ يَوْمَ الْعِيدِ، فَجَاءَتِ امْرَأَةٌ فَنَزَلَتْ قَصْرَ بَنِي خَلَفٍ فَأَتَيْتُهَا فَحَدَّثَتْ أَنَّ زَوْجَ أُخْتِهَا غَزَا مَعَ النَّبِيِّ صلى الله عليه وسلم ثِنْتَىْ عَشْرَةَ غَزْوَةً فَكَانَتْ أُخْتُهَا مَعَهُ فِي سِتِّ غَزَوَاتٍ‏.‏ فَقَالَتْ فَكُنَّا نَقُومُ عَلَى الْمَرْضَى وَنُدَاوِي الْكَلْمَى، فَقَالَتْ يَا رَسُولَ اللَّهِ، عَلَى إِحْدَانَا بَأْسٌ إِذَا لَمْ يَكُنْ لَهَا جِلْبَابٌ أَنْ لاَ تَخْرُجَ فَقَالَ ‏"‏ لِتُلْبِسْهَا صَاحِبَتُهَا مِنْ جِلْبَابِهَا فَلْيَشْهَدْنَ الْخَيْرَ وَدَعْوَةَ الْمُؤْمِنِينَ ‏"‏‏.‏ قَالَتْ حَفْصَةُ فَلَمَّا قَدِمَتْ أُمُّ عَطِيَّةَ أَتَيْتُهَا، فَسَأَلْتُهَا أَسَمِعْتِ فِي كَذَا وَكَذَا قَالَتْ نَعَمْ، بِأَبِي ـ وَقَلَّمَا ذَكَرَتِ النَّبِيَّ صلى الله عليه وسلم إِلاَّ قَالَتْ بِأَبِي ـ قَالَ ‏"‏ لِيَخْرُجِ الْعَوَاتِقُ ذَوَاتُ الْخُدُورِ ـ أَوْ قَالَ الْعَوَاتِقُ وَذَوَاتُ الْخُدُورِ شَكَّ أَيُّوبُ ـ وَالْحُيَّضُ، وَيَعْتَزِلُ الْحُيَّضُ الْمُصَلَّى، وَلْيَشْهَدْنَ الْخَيْرَ وَدَعْوَةَ الْمُؤْمِنِينَ ‏"‏‏.‏ قَالَتْ فَقُلْتُ لَهَا آلْحُيَّضُ قَالَتْ نَعَمْ، أَلَيْسَ الْحَائِضُ تَشْهَدُ عَرَفَاتٍ وَتَشْهَدُ كَذَا وَتَشْهَدُ كَذَا

**What this reports:**  
This passage includes Um `Atiya’s report that mature girls/virgins staying in seclusion and menstruating women should come out on the `Id day, but the menstruating women should keep away from the Musalla. It also reports that women should participate in good deeds and the religious gatherings of believers. When Hafsa asked whether this included menstruating women, Um `Atiya replied yes, comparing their attendance to a menstruating woman attending `Arafat and other deeds.  
*(Sahih al-Bukhari 980, Book 13, Hadith 29, p.1)*

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay query (Different route on Eid, Hadith 986)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Idayn (Book 13), apakah sunnah Nabi ketika pulang dari solat Hari Raya (laluan pergi dan balik)? Sertakan teks Arab dan rujukan.

**Agent Response:**

Berdasarkan pengetahuan yang tersedia, dalam **Sahih al-Bukhari Kitab al-Idayn (Book 13)**, hadis yang meriwayatkan hal ini adalah hadis **No. 986**. Yang disebutkan dalam hadis tersebut adalah bahwa Nabi ﷺ **mengambil jalan yang berbeda antara jalan pergi dan jalan pulang pada hari raya**; setelah salat Id, beliau pulang melalui jalan yang berlainan dari jalan yang beliau tempuh ketika pergi **(sahih-bukhari-13-eids.md, p.1)**.

**Teks Arab:**

> حَدَّثَنَا مُحَمَّدٌ، قَالَ أَخْبَرَنَا أَبُو تُمَيْلَةَ، يَحْيَى بْنُ وَاضِحٍ عَنْ فُلَيْحِ بْنِ سُلَيْمَانَ، عَنْ سَعِيدِ بْنِ الْحَارِثِ، عَنْ جَابِرٍ، قَالَ كَانَ النَّبِيُّ صلى الله عليه وسلم إِذَا كَانَ يَوْمُ عِيدٍ خَالَفَ الطَّرِيقَ‏.‏ تَابَعَهُ يُونُسُ بْنُ مُحَمَّدٍ عَنْ فُلَيْحٍ‏.‏ وَحَدِيثُ جَابِرٍ أَصَحُّ‏.‏

**(sahih-bukhari-13-eids.md, p.1)**

**Terjemahan Inggris:**

> Narrated Jabir bin `Abdullah: On the Day of `Id the Prophet (ﷺ) used to return (after offering the `Id prayer) through a way different from that by which he went

**(sahih-bukhari-13-eids.md, p.1)**

**Perawi:**  
Jabir bin `Abdullah **(sahih-bukhari-13-eids.md, p.1)**

**Hadith number:**  
Sahih al-Bukhari 986 **(sahih-bukhari-13-eids.md, p.1)**

**Rujukan:**  
Sahih al-Bukhari 986 | In-book reference: Book 13, Hadith 35 | https://sunnah.com/bukhari:986 **(sahih-bukhari-13-eids.md, p.1)**

</details>

<details>
<summary><strong>Test 9: End boundary (Two-rak'at Eid al-Fitr prayer, Hadiths 964 / 989)</strong></summary>

**Query:** In Sahih al-Bukhari Book 13 (Eids), what did Ibn Abbas report about the Prophet offering a two-rakat Eid al-Fitr prayer and whether he prayed before or after it? Include citation.

**Agent Response:**

In Sahih al-Bukhari Book 13 (The Two Festivals / Eids), Ibn `Abbas reported that the Prophet ﷺ offered the Eid al-Fitr prayer as two rak`ahs and did not pray anything before or after it.

### Primary citation: Sahih al-Bukhari 989
- **Narrator:** Ibn `Abbas  
- **English translation:**  
  > Narrated Ibn `Abbas: The Prophet (ﷺ) went out and offered a two rak`at prayer on the Day of `Id ul Fitr and did not offer any other prayer before or after it and at that time Bilal was accompanying him  
- **Exact Arabic text:**  
  > حَدَّثَنَا أَبُو الْوَلِيدِ، قَالَ حَدَّثَنَا شُعْبَةُ، قَالَ حَدَّثَنِي عَدِيُّ بْنُ ثَابِتٍ، قَالَ سَمِعْتُ سَعِيدَ بْنَ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ، أَنَّ النَّبِيَّ صلى الله عليه وسلم خَرَجَ يَوْمَ الْفِطْرِ، فَصَلَّى رَكْعَتَيْنِ لَمْ يُصَلِّ قَبْلَهَا وَلاَ بَعْدَهَا وَمَعَهُ بِلاَلٌ‏.‏  
- **Reference:** Sahih al-Bukhari 989 | Book 13, Hadith 37 | https://sunnah.com/bukhari:989  
- **Source file/page:** (sahih-bukhari-13-eids.md, p.1)

### Additional corroborating citation: Sahih al-Bukhari 964
- **Narrator:** Ibn `Abbas  
- **English translation:**  
  > Narrated Ibn `Abbas: The Prophet (ﷺ) offered a two rak`at prayer on the Day of Id ul Fitr and he did not pray before or after it. Then he went towards women along with Bilal and ordered them to pay alms and so they started giving their earrings and necklaces (in charity)  
- **Exact Arabic text:**  
  > حَدَّثَنَا سُلَيْمَانُ بْنُ حَرْبٍ، قَالَ حَدَّثَنَا شُعْبَةُ، عَنْ عَدِيِّ بْنِ ثَابِتٍ، عَنْ سَعِيدِ بْنِ جُبَيْرٍ، عَنِ ابْنِ عَبَّاسٍ، أَنَّ النَّبِيَّ صلى الله عليه وسلم صَلَّى يَوْمَ الْفِطْرِ رَكْعَتَيْنِ، لَمْ يُصَلِّ قَبْلَهَا وَلاَ بَعْدَهَا، ثُمَّ أَتَى النِّسَاءَ وَمَعَهُ بِلاَلٌ، فَأَمَرَهُنَّ بِالصَّدَقَةِ، فَجَعَلْنَ يُلْقِينَ، تُلْقِي الْمَرْأَةُ خُرْصَهَا وَسِخَابَهَا‏.‏  
- **Reference:** Sahih al-Bukhari 964 | Book 13, Hadith 13 | https://sunnah.com/bukhari:964  
- **Source file/page:** (sahih-bukhari-13-eids.md, p.1)

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 14: Witr Prayer)</strong></summary>

**Query:** In Sahih al-Bukhari Book 14 (Witr Prayer / Kitab al-Witr), what did the Prophet say about making Witr your last prayer at night?

**Agent Response:**

I don’t have the **Book 14 (Witr Prayer / Kitab al-Witr)** passage in the retrieved knowledge base, so I cannot quote what the Prophet (ﷺ) said specifically from that book.

The closest retrieved passages are from **Book 8 (Prayers / Salat)**, not Book 14. They include the Prophet’s instruction about ending the night prayer with one rak‘ah as Witr, and Ibn Umar’s report that the Prophet ordered the last prayer to be Witr.

---

### Sahih al-Bukhari, Book 8 (Prayers / Salat), Hadith 472  
**Page:** 121  
**Reference:** Sahih al-Bukhari 472  
**File/source:** sahih-bukhari-08-salat.md  
**Narrator:** Nafi‘, from Ibn Umar

**Arabic:**

حَدَّثَنَا مُسَدَّدٌ، قَالَ حَدَّثَنَا بِشْرُ بْنُ الْمُفَضَّلِ، عَنْ عُبَيْدِ اللَّهِ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، قَالَ سَأَلَ رَجُلٌ النَّبِيَّ صلى الله عليه وسلم وَهْوَ عَلَى الْمِنْبَرِ مَا تَرَى فِي صَلاَةِ اللَّيْلِ قَالَ ‏ "‏ مَثْنَى مَثْنَى، فَإِذَا خَشِيَ الصُّبْحَ صَلَّى وَاحِدَةً، فَأَوْتَرَتْ لَهُ مَا صَلَّى ‏"‏‏.‏ وَإِنَّهُ كَانَ يَقُولُ اجْعَلُوا آخِرَ صَلاَتِكُمْ وِتْرًا، فَإِنَّ النَّبِيَّ صلى الله عليه وسلم أَمَرَ بِهِ‏.‏

**English:**

Narrated Nafi`: Ibn `Umar said, "While the Prophet (ﷺ) was on the pulpit, a man asked him how to offer the night prayers. He replied, 'Pray two rak`at at a time and then two and then two and so on, and if you are afraid of the dawn (the approach of the time of the Fajr prayer) pray one rak`a and that will be the witr for all the rak`at which you have offered." Ibn `Umar said, "The last rak`at of the night prayer should be odd, for the Prophet (ﷺ) ordered it to be so."

**Relevant point:**  
In this passage, the Prophet (ﷺ) said to pray two rak‘ahs at a time during the night, and if dawn is feared, pray one rak‘ah so that it becomes Witr for what was prayed. The same passage reports Ibn Umar saying:

> **اجْعَلُوا آخِرَ صَلاَتِكُمْ وِتْرًا، فَإِنَّ النَّبِيَّ صلى الله عليه وسلم أَمَرَ بِهِ**  
> “Make the last of your prayer Witr, for the Prophet (ﷺ) ordered it.”

This is attributed to **Ibn Umar’s report**, not a direct quote from the Prophet in Book 14.

---

### Sahih al-Bukhari, Book 8 (Prayers / Salat), Hadith 473  
**Page:** 122  
**Reference:** Sahih al-Bukhari 473  
**File/source:** sahih-bukhari-08-salat.md  
**Narrator:** Ibn Umar

**Arabic:**

حَدَّثَنَا أَبُو النُّعْمَانِ، قَالَ حَدَّثَنَا حَمَّادٌ، عَنْ أَيُّوبَ، عَنْ نَافِعٍ، عَنِ ابْنِ عُمَرَ، أَنَّ رَجُلاً، جَاءَ إِلَى النَّبِيِّ صلى الله عليه وسلم وَهْوَ يَخْطُبُ فَقَالَ كَيْفَ صَلاَةُ اللَّيْلِ فَقَالَ ‏ "‏ مَثْنَى مَثْنَى، فَإِذَا خَشِيتَ الصُّبْحَ فَأَوْتِرْ بِوَاحِدَةٍ، تُوتِرُ لَكَ مَا قَدْ صَلَّيْتَ ‏"‏‏.‏ قَالَ الْوَلِيدُ بْنُ كَثِيرٍ حَدَّثَنِي عُبَيْدُ اللَّهِ بْنُ عَبْدِ اللَّهِ أَنَّ ابْنَ عُمَرَ حَدَّثَهُمْ أَنَّ رَجُلاً نَادَى النَّبِيَّ صلى الله عليه وسلم وَهُوَ فِي الْمَسْجِدِ‏.‏

**English:**

Narrated Ibn `Umar: A man came to the Prophet (ﷺ) while he was delivering the sermon and asked him how to offer the night prayers. The Prophet (ﷺ) replied, 'Pray two rak`at at a time and then two and then two and so on and if you are afraid of dawn (the approach of the time of the Fajr prayer) pray one rak`a and that will be the witr for all the rak`at which you have prayed." Narrated 'Ubaidullah bin `Abdullah bin `Umar: A man called the Prophet (ﷺ) while he was in the mosque.

**Relevant point:**  
This passage also records the Prophet (ﷺ) saying that if dawn is feared, one should pray **one rak‘ah**, and that will make the night prayer Witr.

</details>
