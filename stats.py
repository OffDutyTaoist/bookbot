def get_num_words(text):
    return len(text.split())

def get_char_counts(text):
	counts = {}
	for ch in text.lower():
		counts[ch] = counts.get(ch, 0) + 1
	return counts

def sort_char_counts(counts):
	"""Return a list of dicts like {'char: 'e', 'num': 123}, worted desc by num. Skip non-alphabetic characters (use .isalpha())."""
	lst = []
	for ch, num in counts.items():
		if ch.isalpha():
			lst.append({"char": ch, "num": num})
	lst.sort(key=lambda d: d["num"], reverse=True)
	return lst