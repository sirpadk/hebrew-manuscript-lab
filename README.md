<div dir="rtl">

# מעבדת כתבי יד בעברית

כלי ושיטת עבודה לפענוח כתבי יד ישנים בעברית ובארמית יחד עם Claude: כתובות, פנקסי בית דין, מכתבים ומצבות.

![שני חלונות זה ליד זה: המקור והתעתיק](demo/screenshot.png)

## מה יש כאן
- **סקיל ל־Claude:** השיטה, צעד אחר צעד. קודם צורת האות, אחר כך המשמעות, וכל מילה מסומנת כבטוחה, מסופקת או לא נקראה.
- **תצוגה במסך מפוצל:** המקור מצד אחד ותעתיק באותיות מודרניות מצד שני. מעבר עם העכבר על מילה מראה הגדלה, משמעות ועל מה הקריאה נשענת.
- **מטריצת אותיות:** מילים בטוחות מתפרקות לאותיות, ואלה עוזרות לקרוא מילים לא ברורות של אותו סופר.
- **בדיקת תאריך עברי:** האם היום בשבוע, התאריך העברי והלועזי מתאימים זה לזה.

## התקנה
צריך Python 3.10 ומעלה, ואת `pip install pillow numpy`.

ב־Claude Code:

</div>

```
/plugin marketplace add sirpadk/hebrew-manuscript-lab
/plugin install hebrew-manuscript-lab@hebrew-manuscript-lab
```

<div dir="rtl">

או ידנית: להעתיק את התיקייה `skills/read-hebrew-manuscripts` אל `~/.claude/skills/`.

## שימוש
פותחים את Claude בתיקייה שבה נמצא הצילום, וכותבים למשל:

> תעזור לי לפענח את כתב היד שבקובץ photo.jpg

Claude יוצר תיקייה `manuscript-lab`. פותחים בה את `viewer.html` בלחיצה כפולה ועוקבים אחרי הפענוח. לוחצים על מילה כדי להציע תיקון, ומדביקים אותו בשיחה.

**לנסות בלי מסמך:** להוריד את הריפו ולפתוח את `demo/viewer.html`. זהו כתב יד אמיתי, ברכה לחתונה בעברית מנוקדת, שפוענח בשיטה הזאת: 87 מילים מסומנות כבטוחות ו־6 כמסופקות. מומחה עוד לא בדק את הקריאה.

## חשוב לדעת
- זו עזרה לקריאה, לא תחליף למומחה. שמות, תאריכים וסכומים כדאי לתת לאדם שמכיר את הכתב לבדוק.
- המטריצה מציעה, לא מכריעה. בכל מסמך היא מודדת כמה פעמים צדקה. אותיות מחוברות מבלבלות אותה.
- צילום טוב חשוב יותר מכל כלי: ישר מלמעלה, מקרוב, באור אחיד.
- המסמכים שלכם נשמרים במחשב שלכם, אבל Claude קורא את התמונות כדי לפענח אותן. אל תעלו מסמכים משפחתיים לריפו ציבורי.

</div>

---

## In English
A Claude skill and a small viewer for deciphering old Hebrew and Aramaic handwriting. Claude reads shapes before meaning, marks every word as sure, doubtful or unread, and builds a letter matrix from the sure words of the same scribe. The viewer shows the photo beside the transcription. Its interface is in Hebrew.

Install with the two `/plugin` commands above, or copy `skills/read-hebrew-manuscripts` to `~/.claude/skills/`. It needs Python 3.10+, `pillow` and `numpy`. To try it, open `demo/viewer.html`: a real handwritten wedding blessing in vocalised Hebrew, read with this method (87 words marked sure, 6 doubtful, not checked by an expert).

This helps with reading and does not replace an expert. Your documents stay in your own folder, but Claude reads the images to decipher them.

MIT License.
