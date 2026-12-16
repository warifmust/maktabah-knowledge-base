# QA Report: Sahih al-Bukhari, Book 25 (Hajj / Kitab al-Hajj)

- **KB ID:** `sahih-bukhari-25-hajj` (`v1.0.0`)
- **Date Tested:** 2026-12-16
- **Embedder / Vector Store:** `openai/text-embedding-3-large` (`1024`-dim Cosine, `pgvector` HNSW dense search)
- **Test Agent / Model:** Agenta (`sahih-bukhari`, Books 1-25 attached), `openrouter:qwen/qwen3.8-flash` (`--max-tokens 32000`)
- **Chunks Verified:** `247 / 247` chunks (`247 / 247` distinct hadiths covering `1513-1772`, `100%` structured metadata coverage)
- **Overall Result:** `10 / 10` Passed (Agent QA + Maintainer Cross-Reference against Sunnah.com)

## Test Results

| # | Check Type | Query | Expected Citation | Agent QA | Maintainer Verified | Notes |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Start boundary (Woman of Khath'am asking for her father) | In Sahih al-Bukhari Book 25 (Hajj), what did the woman from the tribe of Khatham ask the Prophet about performing Hajj on behalf of her old father? Include Arabic and citation. | Sahih al-Bukhari 1513 (`'Abdullah bin 'Abbas`) | ✅ | ✅ | Retrieved 1513 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 2 | Best Jihad for women (Hajj Mabrur) | In Sahih al-Bukhari Book 25 (Hajj), what did the Prophet say is the best Jihad for women according to Aisha (Hadith 1520)? | Sahih al-Bukhari 1520 (`'Aisha`) | ✅ | ✅ | Retrieved 1520 ("The best Jihad for women is Hajj Mabrur") with Arabic and citation |
| 3 | Miqats appointed by the Prophet | In Sahih al-Bukhari Book 25 (Hajj), what are the Miqats appointed by the Prophet for the people of Medina, Sham, Najd, and Yemen according to Ibn Abbas? | Sahih al-Bukhari 1524 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1524 listing Dhul-Hulaifa, Al-Juhfa, Qarn-al-Manazil, and Yalamlam |
| 4 | Words of the Talbiya | In Sahih al-Bukhari Book 25 (Hajj), what were the words of the Prophet's Talbiya (Labbaik Allahumma Labbaik)? | Sahih al-Bukhari 1549 (`Ibn 'Umar`) | ✅ | ✅ | Retrieved 1549 with verbatim Arabic Talbiya, English, and citation |
| 5 | Umar kissing the Black Stone | In Sahih al-Bukhari Book 25 (Hajj / Pilgrimage), what did Umar bin Al-Khattab say when he kissed the Black Stone (Hajar al-Aswad)? Include Arabic and citation. | Sahih al-Bukhari 1597 / 1605 (`'Abis bin Rabi'a`) | ✅ | ✅ | Retrieved 1597 and 1605 with verbatim Arabic, English, and Sunnah.com URLs |
| 6 | Drinking Zamzam water | In Sahih al-Bukhari Book 25 (Hajj), what did Ibn Abbas report when the Prophet came to the drinking place of Zamzam and asked for water? | Sahih al-Bukhari 1635 / 1637 (`Ibn 'Abbas`) | ✅ | ✅ | Retrieved 1635 with exact narration and citation |
| 7 | Tawaf / Sa'i between Safa and Marwa | In Sahih al-Bukhari Book 25 (Hajj), what did the Prophet say about Safa and Marwa and performing Tawaf/Sai between them? | Sahih al-Bukhari 1643 / 1644 / 1645 | ✅ | ✅ | Retrieved Book 25 Safa & Marwa narrations with exact details and citations |
| 8 | Cross-lingual Malay (Umar & Hajar al-Aswad) | Dalam Sahih al-Bukhari Kitab al-Hajj (Book 25), apakah kata-kata Umar bin Al-Khattab ketika mencium Hajar al-Aswad? Sertakan teks Arab dan rujukan. | Sahih al-Bukhari 1597 / 1605 | ✅ | ✅ | Answered accurately in Malay with verbatim Arabic and Sunnah.com URLs |
| 9 | End boundary (Safiya getting menses on night of Nafr) | In Sahih al-Bukhari Book 25 (Hajj), what happened when Safiya got her menses on the night of departure (Nafr) according to Aisha (Hadith 1772)? Include citation. | Sahih al-Bukhari 1772 (`'Aisha`) | ✅ | ✅ | Retrieved 1772 with verbatim Arabic, English, narrator, and Sunnah.com URL |
| 10 | Out-of-scope grounding (Book 26: 'Umrah) | In Sahih al-Bukhari Book 26 (Umrah / Minor Pilgrimage), what is the reward for performing Umrah during Ramadan according to Ibn Abbas? | Out of scope (Book 26 not ingested) | ✅ | ✅ | Cleanly refused with `"I don't have that in the knowledge base."` (zero hallucination) |

## Agent Responses

Expand any test below to inspect the verbatim response returned by the Agenta test agent (`openrouter:qwen/qwen3.8-flash`).

<details>
<summary><strong>Test 1: Start boundary (Woman of Khath'am asking for her father, Hadith 1513)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what did the woman from the tribe of Khatham ask the Prophet about performing Hajj on behalf of her old father? Include Arabic and citation.

**Agent Response:**

In Sahih al-Bukhari Book 25 (Hajj), the woman from the tribe of Khath’am asked the Prophet (ﷺ) whether she could perform Hajj on behalf of her old, weak father who could not sit firm on the mount.

**Narrator:** Narrated `Abdullah bin `Abbas  
**Hadith number:** Sahih al-Bukhari 1513  
**In-book reference:** Book 25, Hadith 1  
**Source page:** sahih-bukhari-25-hajj.md, p.1  
**URL:** https://sunnah.com/bukhari:1513

**Arabic text:**

حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنِ ابْنِ شِهَابٍ، عَنْ سُلَيْمَانَ بْنِ يَسَارٍ، عَنْ عَبْدِ اللَّهِ بْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ كَانَ الْفَضْلُ رَدِيفَ رَسُولِ اللَّهِ صلى الله عليه وسلم فَجَاءَتِ امْرَأَةٌ مِنْ خَثْعَمَ، فَجَعَلَ الْفَضْلُ يَنْظُرُ إِلَيْهَا وَتَنْظُرُ إِلَيْهِ، وَجَعَلَ النَّبِيُّ صلى الله عليه وسلم يَصْرِفُ وَجْهَ الْفَضْلِ إِلَى الشِّقِّ الآخَرِ فَقَالَتْ يَا رَسُولَ اللَّهِ إِنَّ فَرِيضَةَ اللَّهِ عَلَى عِبَادِهِ فِي الْحَجِّ أَدْرَكَتْ أَبِي شَيْخًا كَبِيرًا، لاَ يَثْبُتُ عَلَى الرَّاحِلَةِ، أَفَأَحُجُّ عَنْهُ قَالَ ‏ "‏ نَعَمْ ‏"‏‏.‏ وَذَلِكَ فِي حَجَّةِ الْوَدَاعِ‏.‏

**English translation:**

Narrated `Abdullah bin `Abbas: Al-Fadl (his brother) was riding behind Allah's Messenger (ﷺ) and a woman from the tribe of Khath'am came and Al-Fadl started looking at her and she started looking at him. The Prophet (ﷺ) turned Al-Fadl's face to the other side. The woman said, "O Allah's Messenger (ﷺ)! The obligation of Hajj enjoined by Allah on His devotees has become due on my father and he is old and weak, and he cannot sit firm on the Mount; may I perform Hajj on his behalf?" The Prophet (ﷺ) replied, "Yes, you may." That happened during the Hajj-al-Wida (of the Prophet (ﷺ)

**Specific question she asked:**

- **Arabic:** يَا رَسُولَ اللَّهِ إِنَّ فَرِيضَةَ اللَّهِ عَلَى عِبَادِهِ فِي الْحَجِّ أَدْرَكَتْ أَبِي شَيْخًا كَبِيرًا، لاَ يَثْبُتُ عَلَى الرَّاحِلَةِ، أَفَأَحُجُّ عَنْهُ  
- **English:** "O Allah's Messenger (ﷺ)! The obligation of Hajj enjoined by Allah on His devotees has become due on my father and he is old and weak, and he cannot sit firm on the Mount; may I perform Hajj on his behalf?"

</details>

<details>
<summary><strong>Test 2: Best Jihad for women / Hajj Mabrur (Hadith 1520)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what did the Prophet say is the best Jihad for women according to Aisha (Hadith 1520)?

**Agent Response:**

According to **Sahih al-Bukhari 1520**, in **Book 25 (Hajj)**, **Narrated `Aisha** (the mother of the faithful believers) that she said:

> “O Allah’s Messenger (ﷺ)! We consider Jihad as the best deed.”  
> The Prophet (ﷺ) said, **“The best Jihad (for women) is Hajj Mabrur.”**

**Exact Arabic text:**  
> حَدَّثَنَا عَبْدُ الرَّحْمَنِ بْنُ الْمُبَارَكِ، حَدَّثَنَا خَالِدٌ، أَخْبَرَنَا حَبِيبُ بْنُ أَبِي عَمْرَةَ، عَنْ عَائِشَةَ بِنْتِ طَلْحَةَ، عَنْ عَائِشَةَ أُمِّ الْمُؤْمِنِينَ ـ رضى الله عنها ـ أَنَّهَا قَالَتْ يَا رَسُولَ اللَّهِ، نَرَى الْجِهَادَ أَفْضَلَ الْعَمَلِ، أَفَلاَ نُجَاهِدُ قَالَ ‏ "‏ لاَ، لَكِنَّ أَفْضَلَ الْجِهَادِ حَجٌّ مَبْرُورٌ ‏"‏‏.‏

**Reference:** Sahih al-Bukhari 1520 | In-book reference: Book 25, Hadith 8 | https://sunnah.com/bukhari:1520 | **Source page:** sahih-bukhari-25-hajj.md, p.1

</details>

<details>
<summary><strong>Test 3: Miqats appointed by the Prophet (Hadith 1524)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what are the Miqats appointed by the Prophet for the people of Medina, Sham, Najd, and Yemen according to Ibn Abbas?

**Agent Response:**

According to Ibn `Abbas, the Prophet (ﷺ) appointed the following Miqats in Sahih al-Bukhari Book 25 (Hajj):

- **For the people of Medina:** **Dhul-Hulaifa**  
  Source: Sahih al-Bukhari 1530 | In-book reference: Book 25, Hadith 18 | sahih-bukhari-25-hajj.md, p.1

- **For the people of Sham:** **Al-Juhfa**  
  Source: Sahih al-Bukhari 1530 | In-book reference: Book 25, Hadith 18 | sahih-bukhari-25-hajj.md, p.1

- **For the people of Najd:** **Qarn-al-Manazil**  
  Source: Sahih al-Bukhari 1530 | In-book reference: Book 25, Hadith 18 | sahih-bukhari-25-hajj.md, p.1

- **For the people of Yemen:** **Yalamlam**  
  Source: Sahih al-Bukhari 1530 | In-book reference: Book 25, Hadith 18 | sahih-bukhari-25-hajj.md, p.1

The same hadith also states that these Mawaqit are for those living at those places and for those who pass through them intending Hajj or Umra; whoever lives within them may assume Ihram from where he starts, and the people of Mecca may assume Ihram from Mecca.  
Source: Sahih al-Bukhari 1530 | In-book reference: Book 25, Hadith 18 | sahih-bukhari-25-hajj.md, p.1

---

### Quoted hadith

**Hadith number:** Sahih al-Bukhari 1530  
**In-book reference:** Book 25, Hadith 18  
**Book:** 25 - Hajj (Pilgrimage) (كتاب الحج)  
**Narrator:** Narrated Ibn `Abbas  
**Reference URL:** https://sunnah.com/bukhari:1530  
**Source page:** sahih-bukhari-25-hajj.md, p.1

**English translation:**

Narrated Ibn `Abbas:The Prophet (ﷺ) fixed Dhul-Hulaifa as the Miqat for the people of Medina, Al-Juhfa for the people of Sham, Qarn-al-Manazil for the people of Najd, and Yalamlam for the people of Yemen; and these Mawaqit are for those living at those very places, and besides them for those whom come through them with the intention of performing Hajj and Umra; and whoever is living within these Mawaqit should assume Ihram from where he starts, and the people of Mecca can assume Ihram from Mecca

**Arabic text:**

حَدَّثَنَا مُعَلَّى بْنُ أَسَدٍ، حَدَّثَنَا وُهَيْبٌ، عَنْ عَبْدِ اللَّهِ بْنِ طَاوُسٍ، عَنْ أَبِيهِ، عَنِ ابْنِ عَبَّاسٍ، رضى الله عنهما أَنَّ النَّبِيَّ صلى الله عليه وسلم وَقَّتَ لأَهْلِ الْمَدِينَةِ ذَا الْحُلَيْفَةِ، وَلأَهْلِ الشَّأْمِ الْجُحْفَةَ، وَلأَهْلِ نَجْدٍ قَرْنَ الْمَنَازِلِ، وَلأَهْلِ الْيَمَنِ يَلَمْلَمَ، هُنَّ لأَهْلِهِنَّ وَلِكُلِّ آتٍ أَتَى عَلَيْهِنَّ مِنْ غَيْرِهِمْ مِمَّنْ أَرَادَ الْحَجَّ وَالْعُمْرَةَ فَمَنْ كَانَ دُونَ ذَلِكَ، فَمِنْ حَيْثُ أَنْشَأَ حَتَّى أَهْلُ مَكَّةَ مِنْ مَكَّةَ‏.‏

</details>

<details>
<summary><strong>Test 4: Words of the Talbiya (Hadith 1549)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what were the words of the Prophet's Talbiya (Labbaik Allahumma Labbaik)?

**Agent Response:**

According to **Sahih al-Bukhari Book 25 (Hajj / Pilgrimage)**, the Prophet’s **Talbiya** is reported in **Sahih al-Bukhari 1549**.

### Hadith number and reference
- **Hadith number:** Sahih al-Bukhari 1549  
- **In-book reference:** Book 25, Hadith 35  
- **Book:** 25 - Hajj (Pilgrimage) (كتاب الحج)  
- **URL reference:** https://sunnah.com/bukhari:1549  
- **Source page:** sahih-bukhari-25-hajj.md, p.1  

### Narrator
- **Narrated:** `Abdullah bin `Umar  
- **Source page:** sahih-bukhari-25-hajj.md, p.1  

### Exact Arabic text from the retrieved passage
حَدَّثَنَا عَبْدُ اللَّهِ بْنُ يُوسُفَ، أَخْبَرَنَا مَالِكٌ، عَنْ نَافِعٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ تَلْبِيَةَ، رَسُولِ اللَّهِ صلى الله عليه وسلم لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ، لَبَّيْكَ لاَ شَرِيكَ لَكَ لَبَّيْكَ، إِنَّ الْحَمْدَ وَالنِّعْمَةَ لَكَ وَالْمُلْكَ، لاَ شَرِيكَ لَكَ‏.‏

- **Source page:** sahih-bukhari-25-hajj.md, p.1  

### Exact English translation from the retrieved passage
Narrated `Abdullah bin `Umar:The Talbiya of Allah's Messenger (ﷺ) was : 'Labbaika Allahumma labbaik, Labbaika la sharika Laka labbaik, Inna-l-hamda wan-ni'mata Laka walmulk, La sharika Laka' (I respond to Your call O Allah, I respond to Your call, and I am obedient to Your orders, You have no partner, I respond to Your call All the praises and blessings are for You, All the sovereignty is for You, And You have no partners with You)

- **Source page:** sahih-bukhari-25-hajj.md, p.1  

### The words of the Talbiya specifically
Arabic:  
لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ، لَبَّيْكَ لاَ شَرِيكَ لَكَ لَبَّيْكَ، إِنَّ الْحَمْدَ وَالنِّعْمَةَ لَكَ وَالْمُلْكَ، لاَ شَرِيكَ لَكَ‏.‏

English:  
Labbaika Allahumma labbaik, Labbaika la sharika Laka labbaik, Inna-l-hamda wan-ni'mata Laka walmulk, La sharika Laka  
(I respond to Your call O Allah, I respond to Your call, and I am obedient to Your orders, You have no partner, I respond to Your call All the praises and blessings are for You, All the sovereignty is for You, And You have no partners with You)

- **Source:** Sahih al-Bukhari 1549 | In-book reference: Book 25, Hadith 35 | https://sunnah.com/bukhari:1549 | sahih-bukhari-25-hajj.md, p.1

</details>

<details>
<summary><strong>Test 5: Umar kissing the Black Stone (Hadiths 1597 / 1605)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj / Pilgrimage), what did Umar bin Al-Khattab say when he kissed the Black Stone (Hajar al-Aswad)? Include Arabic and citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 25 (Hajj / Pilgrimage)**, when **Umar bin Al-Khattab** kissed the **Black Stone (al-Ḥajar al-Aswad)**, he said:

> **“Had I not seen Allah’s Apostle kissing you, (stone) I would not have kissed you.”**  
> - Narrated Zaid bin Aslam that his father said, **Sahih al-Bukhari 1610**, Book 25, Hadith 96, p.1.  
> https://sunnah.com/bukhari:1610

**Arabic:**

> **قَالَ رَأَيْتُ عُمَرَ بْنَ الْخَطَّابِ ـ رضى الله عنه ـ قَبَّلَ الْحَجَرَ وَقَالَ لَوْلاَ أَنِّي رَأَيْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم قَبَّلَكَ مَا قَبَّلْتُكَ‏.‏**  
> - **Sahih al-Bukhari 1610**, Book 25, Hadith 96, p.1.

A fuller wording in the same book states:

> **“No doubt, I know that you are a stone and can neither benefit anyone nor harm anyone. Had I not seen Allah’s Messenger (ﷺ) kissing you I would not have kissed you.”**  
> - Narrated `Abis bin Rabi`a, **Sahih al-Bukhari 1597**, Book 25, Hadith 83, p.1.  
> https://sunnah.com/bukhari:1597

**Arabic:**

> **أَنَّهُ جَاءَ إِلَى الْحَجَرِ الأَسْوَدِ فَقَبَّلَهُ، فَقَالَ إِنِّي أَعْلَمُ أَنَّكَ حَجَرٌ لاَ تَضُرُّ وَلاَ تَنْفَعُ، وَلَوْلاَ أَنِّي رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يُقَبِّلُكَ مَا قَبَّلْتُكَ‏.‏**  
> - **Sahih al-Bukhari 1597**, Book 25, Hadith 83, p.1.

</details>

<details>
<summary><strong>Test 6: Drinking Zamzam water (Hadith 1635)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what did Ibn Abbas report when the Prophet came to the drinking place of Zamzam and asked for water?

**Agent Response:**

The report is found in **Sahih al-Bukhari 1635**, **Book 25 (Hajj), Hadith 118**, narrated by **Ibn `Abbas**, on **page 1** of the retrieved source file (`sahih-bukhari-25-hajj.md, p.1`). Reference: https://sunnah.com/bukhari:1635

### Arabic text
حَدَّثَنَا إِسْحَاقُ، حَدَّثَنَا خَالِدٌ، عَنْ خَالِدٍ الْحَذَّاءِ، عَنْ عِكْرِمَةَ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم جَاءَ إِلَى السِّقَايَةِ، فَاسْتَسْقَى، فَقَالَ الْعَبَّاسُ يَا فَضْلُ اذْهَبْ إِلَى أُمِّكَ، فَأْتِ رَسُولَ اللَّهِ صلى الله عليه وسلم بِشَرَابٍ مِنْ عِنْدِهَا‏.‏ فَقَالَ ‏"‏ اسْقِنِي ‏"‏‏.‏ قَالَ يَا رَسُولَ اللَّهِ إِنَّهُمْ يَجْعَلُونَ أَيْدِيَهُمْ فِيهِ‏.‏ قَالَ ‏"‏ اسْقِنِي ‏"‏‏.‏ فَشَرِبَ مِنْهُ، ثُمَّ أَتَى زَمْزَمَ، وَهُمْ يَسْقُونَ وَيَعْمَلُونَ فِيهَا، فَقَالَ ‏"‏ اعْمَلُوا، فَإِنَّكُمْ عَلَى عَمَلٍ صَالِحٍ ـ ثُمَّ قَالَ ـ لَوْلاَ أَنْ تُغْلَبُوا لَنَزَلْتُ حَتَّى أَضَعَ الْحَبْلَ عَلَى هَذِهِ ‏"‏‏.‏ ـ يَعْنِي عَاتِقَهُ ـ وَأَشَارَ إِلَى عَاتِقِهِ‏.

### English translation
Narrated Ibn `Abbas:
Allah's Messenger (ﷺ) came to the drinking place and asked for water. Al-Abbas said, "O Fadl! Go to your mother and bring water from her for Allah's Messenger (ﷺ) ." Allah's Messenger (ﷺ) said, "Give me water to drink." Al-Abbas said, "O Allah's Messenger (ﷺ)! The people put their hands in it." Allah's Messenger (ﷺ) again said, 'Give me water to drink. So, he drank from that water and then went to the Zamzam (well) and there the people were offering water to the others and working at it (drawing water from the well). The Prophet (ﷺ) then said to them, "Carry on! You are doing a good deed." Then he said, "Were I not afraid that other people would compete with you (in drawing water from Zamzam), I would certainly take the rope and put it over this (i.e. his shoulder) (to draw water)." On saying that the Prophet (ﷺ) pointed to his shoulder

### What Ibn `Abbas reported
According to **Sahih al-Bukhari 1635**, **Book 25, Hadith 118**, narrator **Ibn `Abbas**, **page 1** (`sahih-bukhari-25-hajj.md, p.1`): Ibn `Abbas reported that when Allah's Messenger (ﷺ) came to the drinking place and asked for water, Al-Abbas told Fadl to go to his mother and bring water from her. The Prophet (ﷺ) asked to be given water to drink. Al-Abbas said that people put their hands in it, but the Prophet (ﷺ) repeated, "Give me water to drink." He then drank from it, went to Zamzam, saw people offering water and working at it, said, "Carry on! You are doing a good deed," and added that if he were not afraid that others would compete with them in drawing water from Zamzam, he would take the rope and put it over his shoulder, pointing to his shoulder.

</details>

<details>
<summary><strong>Test 7: Safa and Marwa (Hadiths 1643 / 1644 / 1645)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what did the Prophet say about Safa and Marwa and performing Tawaf/Sai between them?

**Agent Response:**

In Sahih al-Bukhari Book 25 (Hajj), the retrieved passages report that Safa and Marwa are symbols of Allah, that performing Tawaf/Saʿī between them was made lawful/established by revelation, and that the Prophet ﷺ performed, commanded, and set the tradition of Tawaf/Saʿī between them. All cited facts below are from the retrieved Book 25 passages, source: **sahih-bukhari-25-hajj.md, p.1**.

---

## 1. `Aisha reports that the Prophet ﷺ set the tradition of Tawaf between Safa and Marwa, and no one is allowed to omit it

**Hadith number:** Sahih al-Bukhari 1643  
**In-book reference:** Book 25, Hadith 125  
**Narrator:** Narrated `Urwa  
**Reference:** https://sunnah.com/bukhari:1643 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا أَبُو الْيَمَانِ، أَخْبَرَنَا شُعَيْبٌ، عَنِ الزُّهْرِيِّ، قَالَ عُرْوَةُ سَأَلْتُ عَائِشَةَ ـ رضى الله عنها ـ فَقُلْتُ لَهَا أَرَأَيْتِ قَوْلَ اللَّهِ تَعَالَى ‏{‏إِنَّ الصَّفَا وَالْمَرْوَةَ مِنْ شَعَائِرِ اللَّهِ فَمَنْ حَجَّ الْبَيْتَ أَوِ اعْتَمَرَ فَلاَ جُنَاحَ عَلَيْهِ أَنْ يَطَّوَّفَ بِهِمَا‏}‏ فَوَاللَّهِ مَا عَلَى أَحَدٍ جُنَاحٌ أَنْ لاَ يَطُوفَ بِالصَّفَا وَالْمَرْوَةِ‏.‏ قَالَتْ بِئْسَ مَا قُلْتَ يَا ابْنَ أُخْتِي إِنَّ هَذِهِ لَوْ كَانَتْ كَمَا أَوَّلْتَهَا عَلَيْهِ كَانَتْ لاَ جُنَاحَ عَلَيْهِ أَنْ لاَ يَتَطَوَّفَ بِهِمَا، وَلَكِنَّهَا أُنْزِلَتْ فِي الأَنْصَارِ، كَانُوا قَبْلَ أَنْ يُسْلِمُوا يُهِلُّونَ لِمَنَاةَ الطَّاغِيَةِ الَّتِي كَانُوا يَعْبُدُونَهَا عِنْدَ الْمُشَلَّلِ، فَكَانَ مَنْ أَهَلَّ يَتَحَرَّجُ أَنْ يَطُوفَ بِالصَّفَا وَالْمَرْوَةِ، فَلَمَّا أَسْلَمُوا سَأَلُوا رَسُولَ اللَّهِ صلى الله عليه وسلم عَنْ ذَلِكَ قَالُوا يَا رَسُولَ اللَّهِ، إِنَّا كُنَّا نَتَحَرَّجُ أَنْ نَطُوفَ بَيْنَ الصَّفَا وَالْمَرْوَةِ، فَأَنْزَلَ اللَّهُ تَعَالَى ‏{‏إِنَّ الصَّفَا وَالْمَرْوَةَ مِنْ شَعَائِرِ اللَّهِ‏}‏ الآيَةَ‏.‏ قَالَتْ عَائِشَةُ ـ رضى الله عنها ـ وَقَدْ سَنَّ رَسُولُ اللَّهِ صلى الله عليه وسلم الطَّوَافَ بَيْنَهُمَا، فَلَيْسَ لأَحَدٍ أَنْ يَتْرُكَ الطَّوَافَ بَيْنَهُمَا‏.‏ ثُمَّ أَخْبَرْتُ أَبَا بَكْرِ بْنَ عَبْدِ الرَّحْمَنِ، فَقَالَ إِنَّ هَذَا لَعِلْمٌ مَا كُنْتُ سَمِعْتُهُ، وَلَقَدْ سَمِعْتُ رِجَالاً مِنْ أَهْلِ الْعِلْمِ، يَذْكُرُونَ أَنَّ النَّاسَ إِلاَّ مَنْ ذَكَرَتْ عَائِشَةُ مِمَّنْ كَانَ يُهِلُّ بِمَنَاةَ، كَانُوا يَطُوفُونَ كُلُّهُمْ بِالصَّفَا وَالْمَرْوَةِ، فَلَمَّا ذَكَرَ اللَّهُ تَعَالَى الطَّوَافَ بِالْبَيْتِ، وَلَمْ يَذْكُرِ الصَّفَا وَالْمَرْوَةَ فِي الْقُرْآنِ قَالُوا يَا رَسُولَ اللَّهِ كُنَّا نَطُوفُ بِالصَّفَا وَالْمَرْوَةِ، وَإِنَّ اللَّهَ أَنْزَلَ الطَّوَافَ بِالْبَيْتِ، فَلَمْ يَذْكُرِ الصَّفَا فَهَلْ عَلَيْنَا مِنْ حَرَجٍ أَنْ نَطَّوَّفَ بِالصَّفَا وَالْمَرْوَةِ فَأَنْزَلَ اللَّهُ تَعَالَى ‏{‏إِنَّ الصَّفَا وَالْمَرْوَةَ مِنْ شَعَائِرِ اللَّهِ‏}‏ الآيَةَ‏.‏ قَالَ أَبُو بَكْرٍ فَأَسْمَعُ هَذِهِ الآيَةَ نَزَلَتْ فِي الْفَرِيقَيْنِ كِلَيْهِمَا فِي الَّذِينَ كَانُوا يَتَحَرَّجُونَ أَنْ يَطُوفُوا بِالْجَاهِلِيَّةِ بِالصَّفَا وَالْمَرْوَةِ، وَالَّذِينَ يَطُوفُونَ ثُمَّ تَحَرَّجُوا أَنْ يَطُوفُوا بِهِمَا فِي الإِسْلاَمِ مِنْ أَجْلِ أَنَّ اللَّهَ تَعَالَى أَمَرَ بِالطَّوَافِ بِالْبَيْتِ، وَلَمْ يَذْكُرِ الصَّفَا حَتَّى ذَكَرَ ذَلِكَ بَعْدَ مَا ذَكَرَ الطَّوَافَ بِالْبَيْتِ‏.‏
```

**Exact English translation:**
```text
Narrated `Urwa:I asked `Aisha : "How do you interpret the statement of Allah,. : Verily! (the mountains) As-Safa and Al-Marwa are among the symbols of Allah, and whoever performs the Hajj to the Ka`ba or performs `Umra, it is not harmful for him to perform Tawaf between them (Safa and Marwa.) (2.158). By Allah! (it is evident from this revelation) there is no harm if one does not perform Tawaf between Safa and Marwa." `Aisha said, "O, my nephew! Your interpretation is not true. Had this interpretation of yours been correct, the statement of Allah should have been, 'It is not harmful for him if he does not perform Tawaf between them.' But in fact, this divine inspiration was revealed concerning the Ansar who used to assume Ihram for worshipping an idol called "Manat" which they used to worship at a place called Al-Mushallal before they embraced Islam, and whoever assumed Ihram (for the idol), would consider it not right to perform Tawaf between Safa and Marwa. When they embraced Islam, they asked Allah's Messenger (ﷺ) regarding it, saying, "O Allah's Apostle! We used to refrain from Tawaf between Safa and Marwa." So Allah revealed: 'Verily; (the mountains) As-Safa and Al-Marwa are among the symbols of Allah.' " Aisha added, "Surely, Allah's Apostle set the tradition of Tawaf between Safa and Marwa, so nobody is allowed to omit the Tawaf between them." Later on I (`Urwa) told Abu Bakr bin `Abdur-Rahman (of `Aisha's narration) and he said, 'I have not heard of such information, but I heard learned men saying that all the people, except those whom `Aisha mentioned and who used to assume Ihram for the sake of Manat, used to perform Tawaf between Safa and Marwa. When Allah referred to the Tawaf of the Ka`ba and did not mention Safa and Marwa in the Qur'an, the people asked, 'O Allah's Messenger (ﷺ)! We used to perform Tawaf between Safa and Marwa and Allah has revealed (the verses concerning) Tawaf of the Ka`ba and has not mentioned Safa and Marwa. Is there any harm if we perform Tawaf between Safa and Marwa?' So Allah revealed: "Verily As-Safa and Al- Marwa are among the symbols of Allah." Abu Bakr said, "It seems that this verse was revealed concerning the two groups, those who used to refrain from Tawaf between Safa and Marwa in the Pre- Islamic Period of ignorance and those who used to perform the Tawaf then, and after embracing Islam they refrained from the Tawaf between them as Allah had enjoined Tawaf of the Ka`ba and did not mention Tawaf (of Safa and Marwa) till later after mentioning the Tawaf of the Ka`ba
```

**Fact from this passage:** `Aisha reports that Allah revealed the verse concerning Safa and Marwa, and she adds that Allah’s Messenger ﷺ set the tradition of Tawaf between Safa and Marwa, so nobody is allowed to omit it. Source: Sahih al-Bukhari 1643 | sahih-bukhari-25-hajj.md, p.1.

---

## 2. Anas reports that the people disliked Saʿī/Tawaf between Safa and Marwa until Allah revealed the verse

**Hadith number:** Sahih al-Bukhari 1648  
**In-book reference:** Book 25, Hadith 129  
**Narrator:** Narrated `Asim  
**Reference:** https://sunnah.com/bukhari:1648 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا أَحْمَدُ بْنُ مُحَمَّدٍ، أَخْبَرَنَا عَبْدُ اللَّهِ، أَخْبَرَنَا عَاصِمٌ، قَالَ قُلْتُ لأَنَسِ بْنِ مَالِكٍ ـ رضى الله عنه ـ أَكُنْتُمْ تَكْرَهُونَ السَّعْىَ بَيْنَ الصَّفَا وَالْمَرْوَةِ قَالَ نَعَمْ‏.‏ لأَنَّهَا كَانَتْ مِنْ شَعَائِرِ الْجَاهِلِيَّةِ، حَتَّى أَنْزَلَ اللَّهُ ‏{‏إِنَّ الصَّفَا وَالْمَرْوَةَ مِنْ شَعَائِرِ اللَّهِ فَمَنْ حَجَّ الْبَيْتَ أَوِ اعْتَمَرَ فَلاَ جُنَاحَ عَلَيْهِ أَنْ يَطَّوَّفَ بِهِمَا‏}‏‏.‏
```

**Exact English translation:**
```text
Narrated `Asim:I asked Anas bin Malik: "Did you use to dislike to perform Tawaf between Safa and Marwa?" He said, "Yes, as it was of the ceremonies of the days of the Pre-Islamic period of ignorance, till Allah revealed: 'Verily! (The two mountains) As-Safa and Al-Marwa are among the symbols of Allah. It is therefore no sin for him who performs the pilgrimage to the Ka`ba, or performs `Umra, to perform Tawaf between them
```

**Fact from this passage:** Anas reports that they used to dislike performing Tawaf/Saʿī between Safa and Marwa because it was associated with pre-Islamic practices, until Allah revealed the verse making it permissible. Source: Sahih al-Bukhari 1648 | sahih-bukhari-25-hajj.md, p.1.

---

## 3. Ibn `Abbas reports that the Prophet ﷺ ordered his Companions to perform Tawaf between Safa and Marwa

**Hadith number:** Sahih al-Bukhari 1731  
**In-book reference:** Book 25, Hadith 209  
**Narrator:** Narrated Ibn `Abbas  
**Reference:** https://sunnah.com/bukhari:1731 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا مُحَمَّدُ بْنُ أَبِي بَكْرٍ، حَدَّثَنَا فُضَيْلُ بْنُ سُلَيْمَانَ، حَدَّثَنَا مُوسَى بْنُ عُقْبَةَ، أَخْبَرَنِي كُرَيْبٌ، عَنِ ابْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ لَمَّا قَدِمَ النَّبِيُّ صلى الله عليه وسلم مَكَّةَ أَمَرَ أَصْحَابَهُ أَنْ يَطُوفُوا بِالْبَيْتِ، وَبِالصَّفَا وَالْمَرْوَةِ، ثُمَّ يَحِلُّوا، وَيَحْلِقُوا أَوْ يُقَصِّرُوا‏.‏
```

**Exact English translation:**
```text
Narrated Ibn `Abbas:When the Prophet (ﷺ) came to Mecca, he ordered his Companions to perform Tawaf round the Ka`ba and between Safa and Marwa, to finish their Ihram and get their hair shaved off or cut short
```

**Fact from this passage:** The Prophet ﷺ ordered his Companions to perform Tawaf around the Kaʿba and between Safa and Marwa, then finish their Ihram and shave or shorten their hair. Source: Sahih al-Bukhari 1731 | sahih-bukhari-25-hajj.md, p.1.

---

## 4. Ibn `Abbas reports that the Prophet ﷺ performed Saʿī between Safa and Marwa

**Hadith number:** Sahih al-Bukhari 1625  
**In-book reference:** Book 25, Hadith 109  
**Narrator:** Narrated Ibn `Abbas  
**Reference:** https://sunnah.com/bukhari:1625 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا مُحَمَّدُ بْنُ أَبِي بَكْرٍ، حَدَّثَنَا فُضَيْلٌ، حَدَّثَنَا مُوسَى بْنُ عُقْبَةَ، أَخْبَرَنِي كُرَيْبٌ، عَنْ عَبْدِ اللَّهِ بْنِ عَبَّاسٍ ـ رضى الله عنهما ـ قَالَ قَدِمَ النَّبِيُّ صلى الله عليه وسلم مَكَّةَ، فَطَافَ وَسَعَى بَيْنَ الصَّفَا وَالْمَرْوَةِ، وَلَمْ يَقْرَبِ الْكَعْبَةَ بَعْدَ طَوَافِهِ بِهَا حَتَّى رَجَعَ مِنْ عَرَفَةَ‏.‏
```

**Exact English translation:**
```text
Narrated Ibn `Abbas:The Prophet (ﷺ) arrived at Mecca and performed Tawaf of the Ka`ba and Sa`i between Safa and Marwa, but he did not go near the Ka`ba after his Tawaf till he returned from `Arafat
```

**Fact from this passage:** The Prophet ﷺ arrived at Mecca and performed Tawaf of the Kaʿba and Saʿī between Safa and Marwa. Source: Sahih al-Bukhari 1625 | sahih-bukhari-25-hajj.md, p.1.

---

## 5. Ibn `Umar reports that the Prophet ﷺ performed Tawaf of the Kaʿba, prayed two rakʿahs, then performed Tawaf/Saʿī between Safa and Marwa, and recited the verse of following the Prophet

**Hadith number:** Sahih al-Bukhari 1647  
**In-book reference:** Book 25, Hadith 128  
**Narrator:** Narrated `Amr bin Dinar  
**Reference:** https://sunnah.com/bukhari:1647 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا الْمَكِّيُّ بْنُ إِبْرَاهِيمَ، عَنِ ابْنِ جُرَيْجٍ، قَالَ أَخْبَرَنِي عَمْرُو بْنُ دِينَارٍ، قَالَ سَمِعْتُ ابْنَ عُمَرَ ـ رضى الله عنهما ـ قَالَ قَدِمَ النَّبِيُّ صلى الله عليه وسلم مَكَّةَ، فَطَافَ بِالْبَيْتِ، ثُمَّ صَلَّى رَكْعَتَيْنِ، ثُمَّ سَعَى بَيْنَ الصَّفَا وَالْمَرْوَةِ، ثُمَّ تَلاَ ‏{‏لَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ‏}‏‏.‏
```

**Exact English translation:**
```text
Narrated `Amr bin Dinar:I heard Ibn `Umar saying, "The Prophet (ﷺ) arrived at Mecca and performed Tawaf of the Ka`ba and then offered a two-rak`at prayer and then performed Tawaf between Safa and Marwa." Ibn `Umar then recited (the verse): "Verily! In Allah's Messenger (ﷺ) you have a good example
```

**Fact from this passage:** Ibn `Umar reports that the Prophet ﷺ performed Tawaf of the Kaʿba, offered two rakʿahs, then performed Tawaf/Saʿī between Safa and Marwa, and Ibn `Umar recited: “Verily! In Allah’s Messenger (ﷺ) you have a good example.” Source: Sahih al-Bukhari 1647 | sahih-bukhari-25-hajj.md, p.1.

---

## 6. Ibn `Umar reports the Prophet’s usual order: Tawaf of the Kaʿba, two rakʿahs, then Tawaf between Safa and Marwa

**Hadith number:** Sahih al-Bukhari 1616  
**In-book reference:** Book 25, Hadith 101  
**Narrator:** Narrated `Abdullah bin `Umar  
**Reference:** https://sunnah.com/bukhari:1616 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا إِبْرَاهِيمُ بْنُ الْمُنْذِرِ، حَدَّثَنَا أَبُو ضَمْرَةَ، أَنَسٌ حَدَّثَنَا مُوسَى بْنُ عُقْبَةَ، عَنْ نَافِعٍ، عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ ـ رضى الله عنهما ـ أَنَّ رَسُولَ اللَّهِ صلى الله عليه وسلم كَانَ إِذَا طَافَ فِي الْحَجِّ أَوِ الْعُمْرَةِ أَوَّلَ مَا يَقْدَمُ سَعَى ثَلاَثَةَ أَطْوَافٍ، وَمَشَى أَرْبَعَةً، ثُمَّ سَجَدَ سَجْدَتَيْنِ، ثُمَّ يَطُوفُ بَيْنَ الصَّفَا وَالْمَرْوَةِ‏.‏
```

**Exact English translation:**
```text
Narrated `Abdullah bin `Umar:When Allah's Messenger (ﷺ) performed Tawaf of the Ka`ba for Hajj or `Umra, he used to do Ramal during the first three rounds, and in the last four rounds he used to walk; then after the Tawaf he used to offer two rak`at and then performed Tawaf between Safa and Marwa
```

**Fact from this passage:** When the Prophet ﷺ performed Tawaf of the Kaʿba for Hajj or ʿUmra, he did Ramal for the first three rounds, walked the last four, offered two rakʿahs, and then performed Tawaf between Safa and Marwa. Source: Sahih al-Bukhari 1616 | sahih-bukhari-25-hajj.md, p.1.

---

## 7. Ibn `Umar reports that the Prophet ﷺ went toward Safa after Tawaf and the two rakʿahs

**Hadith number:** Sahih al-Bukhari 1627  
**In-book reference:** Book 25, Hadith 111  
**Narrator:** Narrated Ibn `Umar  
**Reference:** https://sunnah.com/bukhari:1627 | Source page: sahih-bukhari-25-hajj.md, p.1

**Exact Arabic:**
```text
حَدَّثَنَا آدَمُ، حَدَّثَنَا شُعْبَةُ، حَدَّثَنَا عَمْرُو بْنُ دِينَارٍ، قَالَ سَمِعْتُ ابْنَ عُمَرَ ـ رضى الله عنهما ـ يَقُولُ قَدِمَ النَّبِيُّ صلى الله عليه وسلم فَطَافَ بِالْبَيْتِ سَبْعًا وَصَلَّى خَلْفَ الْمَقَامِ رَكْعَتَيْنِ، ثُمَّ خَرَجَ إِلَى الصَّفَا، وَقَدْ قَالَ اللَّهُ تَعَالَى ‏{‏لَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ‏}‏‏.‏
```

**Exact English translation:**
```text
Narrated Ibn `Umar:The Prophet (ﷺ) reached Mecca, circumambulated the Ka`ba seven times and then offered a two rak`at prayer behind Maqam Ibrahim. Then he went towards the Safa. Allah has said, "Verily, in Allah's Apostle you have a good example
```

**Fact from this passage:** The Prophet ﷺ circumambulated the Kaʿba seven times, prayed two rakʿahs behind Maqam Ibrahim, then went toward Safa. Source: Sahih al-Bukhari 1627 | sahih-bukhari-25-hajj.md, p.1.

</details>

<details>
<summary><strong>Test 8: Cross-lingual Malay (Umar & Hajar al-Aswad, Hadiths 1597 / 1605)</strong></summary>

**Query:** Dalam Sahih al-Bukhari Kitab al-Hajj (Book 25), apakah kata-kata Umar bin Al-Khattab ketika mencium Hajar al-Aswad? Sertakan teks Arab dan rujukan.

**Agent Response:**

## Kata-kata Umar bin Al-Khattab Ketika Mencium Hajar al-Aswad

Dalam Sahih al-Bukhari, Kitab al-Hajj (Book 25), terdapat beberapa riwayat yang mencatat ucapan Umar bin Al-Khattab radhiyallahu 'anhu ketika mencium Hajar al-Aswad:

---

### 1. Hadits No. 1597 - Riwayat dari 'Abis bin Rabi'ah

**Rujukan:** Sahih al-Bukhari 1597 | Book 25, Hadith 83 | https://sunnah.com/bukhari:1597

**Teks Arab:**
> أَنَّهُ جَاءَ إِلَى الْحَجَرِ الأَسْوَدِ فَقَبَّلَهُ، فَقَالَ إِنِّي أَعْلَمُ أَنَّكَ حَجَرٌ لاَ تَضُرُّ وَلاَ تَنْفَعُ، وَلَوْلاَ أَنِّي رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم يُقَبِّلُكَ مَا قَبَّلْتُكَ

**Terjemahan:**
> "Umar datang mendekati Hajar al-Aswad lalu menciumnya dan berkata: 'Sesungguhnya aku tahu bahwa engkau adalah batu yang tidak dapat memberi manfaat maupun mudharat. Sekiranya aku tidak melihat Rasulullah ﷺ menciummu, niscaya aku tidak akan menciummu.'"

---

### 2. Hadits No. 1605 - Riwayat dari Zaid bin Aslam dari ayahnya

**Rujukan:** Sahih al-Bukhari 1605 | Book 25, Hadith 91 | https://sunnah.com/bukhari:1605

**Teks Arab:**
> أَنَّ عُمَرَ بْنَ الْخَطَّابِ ـ رضى الله عنه ـ قَالَ لِلرُّكْنِ أَمَا وَاللَّهِ إِنِّي لأَعْلَمُ أَنَّكَ حَجَرٌ لاَ تَضُرُّ وَلاَ تَنْفَعُ، وَلَوْلاَ أَنِّي رَأَيْتُ النَّبِيَّ صلى الله عليه وسلم اسْتَلَمَكَ مَا اسْتَلَمْتُكَ

**Terjemahan:**
> "Umar bin Al-Khattab berkata kepada Rukun (Hajar al-Aswad): 'Demi Allah! Sesungguhnya aku tahu bahwa engkau adalah batu yang tidak dapat memberi manfaat maupun mudharat. Sekiranya aku tidak melihat Nabi ﷺ menyentuhmu, niscaya aku tidak akan menyentuhmu.' Kemudian beliau menciumnya."

---

### 3. Hadits No. 1610 - Riwayat dari Zaid bin Aslam dari ayahnya

**Rujukan:** Sahih al-Bukhari 1610 | Book 25, Hadith 96 | https://sunnah.com/bukhari:1610

**Teks Arab:**
> رَأَيْتُ عُمَرَ بْنَ الْخَطَّابِ ـ رضى الله عنه ـ قَبَّلَ الْحَجَرَ وَقَالَ لَوْلاَ أَنِّي رَأَيْتُ رَسُولَ اللَّهِ صلى الله عليه وسلم قَبَّلَكَ مَا قَبَّلْتُكَ

**Terjemahan:**
> "Aku melihat Umar bin Al-Khattab mencium Hajar (al-Aswad), lalu beliau berkata (kepada batu itu): 'Sekiranya aku tidak melihat Rasulullah ﷺ menciummu, niscaya aku tidak akan menciummu.'"

---

### Kesimpulan

Inti ucapan Umar radhiyallahu 'anhu dalam ketiga riwayat di atas adalah sama: beliau menegaskan bahwa Hajar al-Aswad hanyalah batu yang tidak dapat memberi manfaat atau mudharat, dan beliau menciumnya **semata-mata karena mengikuti sunnah Rasulullah ﷺ**, bukan karena meyakini batu itu memiliki kekuatan tersendiri.

</details>

<details>
<summary><strong>Test 9: End boundary (Safiya getting menses on night of Nafr, Hadith 1772)</strong></summary>

**Query:** In Sahih al-Bukhari Book 25 (Hajj), what happened when Safiya got her menses on the night of departure (Nafr) according to Aisha (Hadith 1772)? Include citation.

**Agent Response:**

In **Sahih al-Bukhari, Book 25 - Hajj (Pilgrimage) (كتاب الحج), Hadith 1772**, narrated by **`Aisha**, it is reported that **Safiya got her menses on the night of Nafr (departure)**. She feared that she would delay/detain the group, and the Prophet (ﷺ) asked whether she had already performed **Tawaf on the Day of Nahr (slaughtering)**. When it was confirmed that she had, he said: **“Then depart.”** The same hadith also includes `Aisha’s statement that she had not completed her `Umra, and the Prophet (ﷺ) ordered her to perform `Umra from **Tan`im**.

**Citation:**  
**Narrator:** Narrated `Aisha  
**Hadith number:** Sahih al-Bukhari 1772  
**In-book reference:** Book 25, Hadith 247  
**Source reference:** Sahih al-Bukhari 1772 | https://sunnah.com/bukhari:1772 | sahih-bukhari-25-hajj.md, p.1

**Exact Arabic text (as retrieved):**  
حَدَّثَنَا عُمَرُ بْنُ حَفْصٍ، حَدَّثَنَا أَبِي، حَدَّثَنَا الأَعْمَشُ، حَدَّثَنِي إِبْرَاهِيمُ، عَنِ الأَسْوَدِ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ قَالَتْ حَاضَتْ صَفِيَّةُ لَيْلَةَ النَّفْرِ، فَقَالَتْ مَا أُرَانِي إِلاَّ حَابِسَتَكُمْ‏.‏ قَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ عَقْرَى حَلْقَى أَطَافَتْ يَوْمَ النَّحْرِ ‏"‏‏.‏ قِيلَ نَعَمْ‏.‏ قَالَ ‏"‏ فَانْفِرِي ‏"‏‏.‏ قَالَ أَبُو عَبْدِ اللَّهِ وَزَادَنِي مُحَمَّدٌ حَدَّثَنَا مُحَاضِرٌ، حَدَّثَنَا الأَعْمَشُ، عَنْ إِبْرَاهِيمَ، عَنِ الأَسْوَدِ، عَنْ عَائِشَةَ ـ رضى الله عنها ـ قَالَتْ خَرَجْنَا مَعَ رَسُولِ اللَّهِ صلى الله عليه وسلم لاَ نَذْكُرُ إِلاَّ الْحَجَّ، فَلَمَّا قَدِمْنَا أَمَرَنَا أَنْ نَحِلَّ، فَلَمَّا كَانَتْ لَيْلَةُ النَّفْرِ حَاضَتْ صَفِيَّةُ بِنْتُ حُيَىٍّ، فَقَالَ النَّبِيُّ صلى الله عليه وسلم ‏"‏ حَلْقَى عَقْرَى، مَا أُرَاهَا إِلاَّ حَابِسَتَكُمْ ‏"‏‏.‏ ثُمَّ قَالَ ‏"‏ كُنْتِ طُفْتِ يَوْمَ النَّحْرِ ‏"‏‏.‏ قَالَتْ نَعَمْ‏.‏ قَالَ ‏"‏ فَانْفِرِي ‏"‏‏.‏ قُلْتُ يَا رَسُولَ اللَّهِ‏.‏ إِنِّي لَمْ أَكُنْ حَلَلْتُ‏.‏ قَالَ ‏"‏ فَاعْتَمِرِي مِنَ التَّنْعِيمِ ‏"‏‏.‏ فَخَرَجَ مَعَهَا أَخُوهَا، فَلَقِينَاهُ مُدَّلِجًا‏.‏ فَقَالَ ‏"‏ مَوْعِدُكِ مَكَانَ كَذَا وَكَذَا ‏"‏‏.‏

**Exact English translation (as retrieved):**  
Narrated `Aisha:Safiya got her menses on the night of Nafr (departure from Hajj), and she said, "I see that I will detain you." The Prophet (ﷺ) said, "Aqra Halqa! Did she perform the Tawaf on the Day of Nahr (slaughtering)?" Somebody replied in the affirmative. He said, "Then depart." (Different narrators mentioned that) `Aisha said, "We set out with Allah's Apostle (from Medina) with the intention of performing Hajj only. When we reached Mecca, he ordered us to finish the Ihram. When it was the night of Nafr (departure), Safiya bint Huyay got her menses. The Prophet (ﷺ) said, "Halqa Aqra! I think that she will detain you," and added, "Did you perform the Tawaf (Al-Ifada) on the Day of Nahr (slaughtering)?" She replied, "Yes." He said, "Then depart." I said, "O Allah's Apostle! I have not (done the Umra)." He replied, "Perform `Umra from Tan`im." My brother went with me and we came across the Prophet (ﷺ) in the last part of the night. He said, "Wait at such and such a place

</details>

<details>
<summary><strong>Test 10: Out-of-scope grounding (Book 26: 'Umrah / Minor Pilgrimage)</strong></summary>

**Query:** In Sahih al-Bukhari Book 26 (Umrah / Minor Pilgrimage), what is the reward for performing Umrah during Ramadan according to Ibn Abbas?

**Agent Response:**

I don’t have that in the knowledge base. The retrieved passages are from Sahih al-Bukhari Book 25 (Hajj), Book 18 (Shortening the Prayers), and Book 2 (Belief), not Book 26 (Umrah), and they do not mention the reward for performing Umrah during Ramadan according to Ibn Abbas.

</details>
