"""Typing test implementation"""

from utils import (
    lower,
    split,
    remove_punctuation,
    lines_from_file,
    count,
    deep_convert_to_tuple,
)
from ucb import main, interact, trace
from datetime import datetime
import random


###########
# Phase 1 #
###########


def pick(passages: list[str], select, k: int) -> str:
    """Return the Kth passage from PASSAGES for which the SELECT function returns True.
    If there are fewer than K such passages, return an empty string.

    Arguments:
        passages: a list of strings representing passages
        select: a function that returns True for passages that meet its criteria
        k: an integer representing which passage to return

    >>> ps = ['hi', 'how are you', 'fine']
    >>> s = lambda p: len(p) <= 4
    >>> pick(ps, s, 0)
    'hi'
    >>> pick(ps, s, 1)
    'fine'
    >>> pick(ps, s, 2)
    ''
    """
    "*** YOUR CODE HERE ***"
    length=0
    flag=0
    for x in passages:
        if select(x)==True:
            if length==k:
                print(f"'{x}'")
                flag=1
            length+=1
    if flag==0:
        print("''")




def about(keywords: list[str]):
    """Return a function that takes in a passage and returns whether
    that passage contains one of the words in keywords.

    Arguments:
        keywords: a list of keywords

    >>> about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 0)
    'Cute Dog!'
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup.'], about_dogs, 1)
    'Nice pup.'
    """
    assert all([lower(x) == x for x in keywords]), "keywords should be lowercase."

    "*** YOUR CODE HERE ***"
    def helper(passage):
        for x in remove_punctuation(passage).lower().split():
            if x in keywords:
                return True
        return False
    return helper


def accuracy(typed: str, source: str) -> float:
    """Return the accuracy (percentage of words typed correctly) of TYPED
    compared to the corresponding words in SOURCE.

    Arguments:
        typed: a string that may contain typos
        source: a model string without errors

    >>> accuracy('Cute Dog!', 'Cute Dog.')
    50.0
    >>> accuracy('A Cute Dog!', 'Cute Dog.')
    0.0
    >>> accuracy('cute Dog.', 'Cute Dog.')
    50.0
    >>> accuracy('Cute Dog. I say!', 'Cute Dog.')
    50.0
    >>> accuracy('Cute', 'Cute Dog.')
    100.0
    >>> accuracy('', 'Cute Dog.')
    0.0
    >>> accuracy('', '')
    100.0
    """
    typed_words = split(typed)
    source_words = split(source)
    "*** YOUR CODE HERE ***"
    if len(typed_words)==0 or len(source_words)==0:
        if len(typed_words)==len(source_words):
            return 100.0
        return 0.0
    length=min(len(typed_words),len(source_words))
    accurate_count=0
    for i in range(length):
        if typed_words[i]==source_words[i]:
            accurate_count+=1
    return accurate_count/len(typed_words)*100




def wpm(typed: str, elapsed: float) -> float:
    """Return the words-per-minute (WPM) of the TYPED string.

    Arguments:
        typed: an entered string
        elapsed: an amount of time in seconds

    >>> wpm('hello friend hello buddy hello', 15)
    24.0
    >>> wpm('0123456789',60)
    2.0
    """
    assert elapsed > 0, "Elapsed time must be positive"
    "*** YOUR CODE HERE ***"
    return len(typed)/5/(elapsed/60)

################
# Phase 4 (EC) #
################


def memo(f):
    """A general memoization decorator."""
    cache = {}

    def memoized(*args):
        immutable_args = deep_convert_to_tuple(args)  # convert *args into a tuple representation
        if immutable_args not in cache:
            result = f(*immutable_args)
            cache[immutable_args] = result
            return result
        return cache[immutable_args]

    return memoized


def memo_diff(diff_function):
    """A memoization function."""
    cache = {}

    def memoized(typed, source, limit):
        "*** YOUR CODE HERE ***"
        # 1) 查小本本：这对 (typed, source) 以前见过吗？
        if (typed, source) in cache:
            value, old_limit = cache[(typed, source)]
            # 2) 当时用的 limit 比这次还大（信息更足）→ 缓存可信，直接抄
            if limit <= old_limit:
                return value
            # 否则往下走：小本本的信息不够，必须重算

        # 3) 老老实实用 diff_function 算
        result = diff_function(typed, source, limit)

        # 4) 存成元组 (答案, 这次的 limit)，覆盖旧记录也没关系
        cache[(typed, source)] = (result, limit)

        # 5) 返回算出来的结果
        return result

    return memoized


###########
# Phase 2 #
###########

@memo
def autocorrect(typed_word: str, word_list: list[str], diff_function, limit: int) -> str:
    """Returns the element of WORD_LIST that has the smallest difference
    from TYPED_WORD based on DIFF_FUNCTION. If multiple words are tied for the smallest difference,
    return the one that appears closest to the front of WORD_LIST. If the
    lowest difference is greater than LIMIT, return TYPED_WORD instead.

    Arguments:
        typed_word: a string representing a word that may contain typos
        word_list: a list of strings representing source words
        diff_function: a function quantifying the difference between two words
        limit: a number

    >>> ten_diff = lambda w1, w2, limit: 10 # Always returns 10
    >>> autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)
    'butter'
    >>> first_diff = lambda w1, w2, limit: (1 if w1[0] != w2[0] else 0) # Checks for matching first char
    >>> autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)
    'testing'
    """
    "*** YOUR CODE HERE ***"
    if typed_word in word_list :
        return typed_word
    delta_diff=diff_function(typed_word,word_list[0],limit)
    index=word_list[0]
    for x in word_list:
        if diff_function(typed_word,x,limit)<=limit:
            if diff_function(typed_word,x,limit)<delta_diff:
                delta_diff=diff_function(typed_word,x,limit)
                index=x
    if delta_diff>limit:
        return typed_word
    else:
        return index

def furry_fixes(typed: str, source: str, limit: int) -> int:
    """A diff function for autocorrect that determines how many letters
    in TYPED need to be substituted to create SOURCE, then adds the difference in
    their lengths to this value and returns the result.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of chars that must change

    >>> big_limit = 10
    >>> furry_fixes("nice", "rice", big_limit)    # Substitute: n -> r
    1
    >>> furry_fixes("range", "rungs", big_limit)  # Substitute: a -> u, e -> s
    2
    >>> furry_fixes("pill", "pillage", big_limit) # Don't substitute anything, length difference of 3.
    3
    >>> furry_fixes("roses", "arose", big_limit)  # Substitute: r -> a, o -> r, s -> o, e -> s, s -> e
    5
    >>> furry_fixes("rose", "hello", big_limit)   # Substitute: r->h, o->e, s->l, e->l, length difference of 1.
    5
    """
    "*** YOUR CODE HERE ***"
    """assert False, 'Remove this line'"""
    delta_len=max(len(typed),len(source))-min(len(typed),len(source))
    valid_len=min(len(typed),len(source))
    if valid_len==0:
        return 0
    if limit<0:
        return 0
    if len(typed)>=len(source):
        if (typed[len(typed)-delta_len-1]!=source[len(source)-1]):
            return delta_len+1+furry_fixes(typed[:-1-delta_len],source[:-1],limit-1)
        else:
            return delta_len+furry_fixes(typed[:-1-delta_len],source[:-1],limit)
    else:
        if (typed[len(typed)-1]!=source[len(source)-1-delta_len]):
            return delta_len+1+furry_fixes(typed[:-1],source[:-1-delta_len],limit-1)
        else:
            return delta_len+furry_fixes(typed[:-1],source[:-1-delta_len],limit)

@memo_diff
def minimum_mewtations(typed: str, source: str, limit: int) -> int:
    """A diff function for autocorrect that computes the edit distance from TYPED to SOURCE.
    This function takes in a string TYPED, a string SOURCE, and a number LIMIT.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of edits

    >>> big_limit = 10
    >>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
    2
    >>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
    2
    >>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
    3
    """
    """assert False, 'Remove this line'"""
    # if min(len(typed),len(source))==0: # Base cases should go here, you may add more base cases as needed.
    #     "*** YOUR CODE HERE ***"
    #     return max(len(typed),len(source))
    # # Recursive cases should go below here
    # if limit<0: # Feel free to remove or add additional cases
    #     "*** YOUR CODE HERE ***"
    #     return 0
    if typed == source:          # 新增：完全一样 → 0（必须先判，否则 limit=0 时相同的词会错返 1）
        return 0
    if min(len(typed), len(source)) == 0:
        return max(len(typed), len(source))
    if limit == 0:               # 新增：还有差异但预算没了 → 立刻返回 1
        return 1
    if limit < 0:
        return 0
    else:
        if typed[0]==source[0]:
            return minimum_mewtations(typed[1:],source[1:],limit)
        else:
            add =  1+minimum_mewtations(typed,source[1:],limit-1)# Fill in these lines
            remove = 1+minimum_mewtations(typed[1:],source,limit-1)
            substitute = 1+minimum_mewtations(typed[1:],source[1:],limit-1)
        "*** YOUR CODE HERE ***"
        return min(add,remove,substitute)

# Ignore the line below
minimum_mewtations = count(minimum_mewtations)  # type: ignore


def final_diff(typed: str, source: str, limit: int) -> int:
    """A diff function that takes in a string TYPED, a string SOURCE, and a number LIMIT.
    If you implement this function, it will be used."""
    assert False, "Remove this line to use your final_diff function."


FINAL_DIFF_LIMIT = 6  # REPLACE THIS WITH YOUR LIMIT


###########
# Phase 3 #
###########


def report_progress(typed: list[str], source: list[str], user_id: int, upload) -> float:
    """Upload a report of your id and progress so far to the multiplayer server.
    Returns the progress so far.

    Arguments:
        typed: a list of the words typed so far
        source: a list of the words in the typing source
        user_id: a number representing the id of the current user
        upload: a function used to upload progress to the multiplayer server

    >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
    >>> # The above function displays progress in the format ID: __, Progress: __
    >>> print_progress({'id': 1, 'progress': 0.6})
    ID: 1 Progress: 0.6
    >>> typed = ['how', 'are', 'you']
    >>> source = ['how', 'are', 'you', 'doing', 'today']
    >>> report_progress(typed, source, 2, print_progress)
    ID: 2 Progress: 0.6
    0.6
    >>> report_progress(['how', 'aree'], source, 3, print_progress)
    ID: 3 Progress: 0.2
    0.2
    """
    "*** YOUR CODE HERE ***"
    def helper(typed: list[str], source: list[str]):
        if len(typed)>0 and typed[0]==source[0]:
            return 1+helper(typed[1:],source[1:])
        else:
            return 0
    upload({'id': user_id, 'progress': helper(typed,source)/len(source)})
    return helper(typed,source)/len(source)


def time_per_word(words: list[str], player_timestamps: list[list[int]]) -> dict:
    """Return a dictionary {'words': words, 'times': times} where times
    is a list of lists that stores the durations it took each player to type
    each word in words.

    Arguments:
        words: a list of words, in the order they are typed.
        player_timestamps: A list of lists of timestamps including the time
                          each player started typing, followed by the time each
                          player finished typing each word.

    >>> p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
    >>> result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
    >>> result['words']
    ['collar', 'plush', 'blush', 'repute']
    >>> result['times']
    [[6, 3, 6, 2], [10, 6, 1, 2]]
    """
    tpp = player_timestamps  # A shorter name (for convenience)
    "*** YOUR CODE HERE ***"
    times=[]
    for i in player_timestamps:
        inner_times=[]
        for j in range(1,len(i)):
            inner_times.append(i[j]-i[j-1])
        times.append(inner_times)
    return {'words': words, 'times': times}

def fastest_words(words_and_times: dict) -> list[list[str]]:
    """Return a list of lists indicating which words each player typed fastest.
    In case of a tie, the player with the lower index is considered to be the one who typed it the fastest.

    Arguments:
        words_and_times: a dictionary {'words': words, 'times': times} where
        words is a list of the words typed and times is a list of lists of times
        spent by each player typing each word.

    >>> p0 = [5, 1, 3]
    >>> p1 = [4, 1, 6]
    >>> fastest_words({'words': ['Just', 'have', 'fun'], 'times': [p0, p1]})
    [['have', 'fun'], ['Just']]
    >>> p0  # input lists should not be mutated
    [5, 1, 3]
    >>> p1
    [4, 1, 6]
    """
    check_words_and_times(words_and_times)  # verify that the input is properly formed
    words, times = words_and_times['words'], words_and_times['times']
    player_indices = range(len(times))  # contains an *index* for each player
    word_indices = range(len(words))    # contains an *index* for each word
    "*** YOUR CODE HERE ***"
    outer_result=[]
    min_time=[]
    words_index=[]
    for i in word_indices:
        min_time.append(get_time(times,0,i))
        words_index.append(0)
    for i in word_indices:
        for j in player_indices:
            if min_time[i]>get_time(times,j,i):
                min_time[i]=get_time(times,j,i)
                words_index[i]=j
    for i in player_indices:
        inner_result=[]
        for j in word_indices:
            if words_index[j]==i:
                inner_result.append(words[j])
        outer_result.append(inner_result)
    return outer_result
def check_words_and_times(words_and_times):
    """Check that words_and_times is a {'words': words, 'times': times} dictionary
    in which each element of times is a list of numbers the same length as words.
    """
    assert 'words' in words_and_times and 'times' in words_and_times and len(words_and_times) == 2
    words, times = words_and_times['words'], words_and_times['times']
    assert all([type(w) == str for w in words]), "words should be a list of strings"
    assert all([type(t) == list for t in times]), "times should be a list of lists"
    assert all([isinstance(i, (int, float)) for t in times for i in t]), "times lists should contain numbers"
    assert all([len(t) == len(words) for t in times]), "There should be one word per time."


def get_time(times, player_num, word_index):
    """Return the time it took player_num to type the word at word_index,
    given a list of lists of times returned by time_per_word."""
    num_players = len(times)
    num_words = len(times[0])
    assert word_index < len(times[0]), f"word_index {word_index} outside of 0 to {num_words-1}"
    assert player_num < len(times), f"player_num {player_num} outside of 0 to {num_players-1}"
    return times[player_num][word_index]


enable_multiplayer = False  # Change to True when you're ready to race.

##########################
# Command Line Interface #
##########################


def run_typing_test(topics):
    """Measure typing speed and accuracy on the command line."""
    passages = lines_from_file("data/sample_passages.txt")
    random.shuffle(passages)
    select = lambda p: True
    if topics:
        select = about(topics)
    i = 0
    while True:
        source = pick(passages, select, i)
        if not source:
            print("No more passages about", topics, "are available.")
            return
        print("Type the following passage and then press enter/return.")
        print("If you only type part of it, you will be scored only on that part.\n")
        print(source)
        print()

        start = datetime.now()
        typed = input()
        if not typed:
            print("Goodbye.")
            return
        print()

        elapsed = (datetime.now() - start).total_seconds()
        print("Nice work!")
        print("Words per minute:", wpm(typed, elapsed))
        print("Accuracy:        ", accuracy(typed, source))

        print("\nPress enter/return for the next passage or type q to quit.")
        if input().strip() == "q":
            return
        i += 1


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse

    parser = argparse.ArgumentParser(description="Typing Test")
    parser.add_argument("topic", help="Topic word", nargs="*")
    parser.add_argument("-t", help="Run typing test", action="store_true")

    args = parser.parse_args()
    if args.t:
        run_typing_test(args.topic)
