# 15 – String Problems

## The key tool: a frequency array
For lowercase letters, `int[26]` counts each letter. Index 0 is `'a'`, and index 25 is `'z'`.

```java
count[c - 'a']++;       // character manipulation from file 06
```

## 1. Count vowels, consonants, digits and spaces

```java
public class CountTypes {
    public static void main(String[] args) {
        String s = "Java 23 is fun".toLowerCase();
        int vowels = 0, consonants = 0, digits = 0, spaces = 0;
        for (char c : s.toCharArray()) {
            if ("aeiou".indexOf(c) >= 0) vowels++;
            else if (c >= 'a' && c <= 'z') consonants++;
            else if (c >= '0' && c <= '9') digits++;
            else if (c == ' ') spaces++;
        }
        System.out.println(vowels + " " + consonants + " " + digits + " " + spaces);
    }
}
```

Output:

```text
4 5 2 3
```

## 2. Anagram: same letters in a different order
Add for the first string, subtract for the second. Everything must end at 0.

```java
public class Anagram {
    static boolean isAnagram(String a, String b) {
        if (a.length() != b.length()) return false;
        int[] count = new int[26];
        for (int i = 0; i < a.length(); i++) {
            count[a.charAt(i) - 'a']++;
            count[b.charAt(i) - 'a']--;
        }
        for (int x : count) if (x != 0) return false;
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isAnagram("listen", "silent") + " " + isAnagram("rat", "car"));
    }
}
```

Output:

```text
true false
```

## 3. First non-repeating character
First pass counts. The second pass finds the first character with count 1.

```java
public class FirstUnique {
    public static void main(String[] args) {
        String s = "aabbcdd";
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        char answer = '-';
        for (char c : s.toCharArray()) {
            if (count[c - 'a'] == 1) {
                answer = c;
                break;
            }
        }
        System.out.println(answer);
    }
}
```

Output:

```text
c
```

## 4. Reverse the words in a sentence

```java
public class ReverseWords {
    public static void main(String[] args) {
        String s = "I love Java";
        String[] words = s.split(" ");
        StringBuilder sb = new StringBuilder();
        for (int i = words.length - 1; i >= 0; i--) {
            sb.append(words[i]);
            if (i > 0) sb.append(" ");
        }
        System.out.println(sb);
    }
}
```

Output:

```text
Java love I
```

## 5. Compress: "aaabbc" → "a3b2c1"
Keep counting while the next character is the same.

```java
public class Compress {
    public static void main(String[] args) {
        String s = "aaabbc";
        StringBuilder sb = new StringBuilder();
        int count = 1;
        for (int i = 0; i < s.length(); i++) {
            if (i + 1 < s.length() && s.charAt(i) == s.charAt(i + 1)) {
                count++;
            } else {                         // the group ends here
                sb.append(s.charAt(i)).append(count);
                count = 1;
            }
        }
        System.out.println(sb);
    }
}
```

Output:

```text
a3b2c1
```

## 6. Expand with counts of any size: "a3b12" → aaabbbbbbbbbbbb
Build the number digit by digit: `num = num * 10 + digit`.

```java
public class ExpandBig {
    public static void main(String[] args) {
        String s = "a3b12";
        StringBuilder sb = new StringBuilder();
        int i = 0;
        while (i < s.length()) {
            char letter = s.charAt(i++);
            int num = 0;
            while (i < s.length() && Character.isDigit(s.charAt(i))) {
                num = num * 10 + (s.charAt(i) - '0');
                i++;
            }
            for (int k = 0; k < num; k++) sb.append(letter);
        }
        System.out.println(sb);
    }
}
```

Output:

```text
aaabbbbbbbbbbbb
```

## 7. Find a substring without using indexOf
Try every starting position and compare letter by letter.

```java
public class FindSubstring {
    static int find(String text, String p) {
        for (int i = 0; i + p.length() <= text.length(); i++) {
            int j = 0;
            while (j < p.length() && text.charAt(i + j) == p.charAt(j)) j++;
            if (j == p.length()) return i;       // every letter matched
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(find("test123string", "123") + " " + find("abc", "xyz"));
    }
}
```

Output:

```text
4 -1
```

## 8. Longest palindromic substring (expand from the middle)
Every palindrome has a centre. Try each centre, for odd length (`i, i`) and even length (`i, i + 1`).

```java
public class LongestPalindrome {
    static String expand(String s, int l, int r) {
        while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) {
            l--;
            r++;
        }
        return s.substring(l + 1, r);      // l and r went one step too far
    }

    public static void main(String[] args) {
        String s = "xabbay", best = "";
        for (int i = 0; i < s.length(); i++) {
            String odd = expand(s, i, i);
            String even = expand(s, i, i + 1);
            if (odd.length() > best.length()) best = odd;
            if (even.length() > best.length()) best = even;
        }
        System.out.println(best);
    }
}
```

Output:

```text
abba
```

## 9. Print a word in an X shape
This mixes strings with the diagonal rule from the star patterns. The word should have an odd length.

```java
public class WordX {
    public static void main(String[] args) {
        String s = "HELLO";
        int n = s.length();
        for (int i = 0; i < n; i++) {
            StringBuilder row = new StringBuilder();
            for (int j = 0; j < n; j++) {
                if (i == j || i + j == n - 1) row.append(s.charAt(j));
                else row.append('.');
            }
            System.out.println(row);
        }
    }
}
```

Output:

```text
H...O
.E.L.
..L..
.E.L.
H...O
```

## Try yourself
1. Remove duplicate characters from `"programming"`. *(Answer: progamin)*
2. Check whether `"erbottlewat"` is a rotation of `"waterbottle"`. *(Is b inside a + a?)*
3. Capitalise the first letter of every word.
4. Find the longest common prefix of `{"flower", "flow", "flight"}`. *(Answer: fl)*
