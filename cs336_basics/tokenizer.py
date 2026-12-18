from pretokenization_example import find_chunk_boundaries
import regex


BPE_NUM_CHUNKS=4
BPE_PAT= r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""


def train_bpe(input_path: str, vocab_size: int, special_tokens: list[str]):



    with open(..., "rb") as f:
        boundaries = find_chunk_boundaries(f, BPE_NUM_CHUNKS, b"<|endoftext|>")

        # The following is a serial implementation, but you can parallelize this
        # by sending each start/end pair to a set of processes.

        counts = Counter()
        for start, end in zip(boundaries[:-1], boundaries[1:]):
            f.seek(start)
            chunk = f.read(end - start)
            pre_tokens = regex.findall(BPE_PAT, chunk.encode("utf-8"))
            counts.update(pre_tokens)


        print(counts)
            
        merges = []

        vocab = [chr(i): i for i in range(256)] + ord(c)]
        for i in counts:

            

        







def bpe_chunk(chunk):

    return 

    

