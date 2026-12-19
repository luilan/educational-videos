"""tinyllm: generation with a KV cache (episode 14).

Without a cache, every new token runs the whole sequence through the model again. With a cache, each layer keeps the
keys and values of the tokens it has already seen, and each new token costs one position's work.
"""
import torch
import torch.nn.functional as F


@torch.no_grad()
def generate_cached(m, prompt_ids, n, temperature=0.8, top_k=50, eot=None):
    c = m.c
    ids = list(prompt_ids)
    caches = [None] * len(m.blocks)
    x_in = torch.tensor([ids])
    pos0 = 0
    out = []
    for step in range(n):
        T = x_in.shape[1]
        if pos0 + T > c.ctx:
            break
        x = m.tok(x_in) + m.pos(torch.arange(pos0, pos0 + T))
        for li, b in enumerate(m.blocks):
            B, T_, D = x.shape
            q, k, v = b.qkv(b.ln1(x)).split(D, dim=2)
            q, k, v = (t.view(B, T_, b.heads, D // b.heads).transpose(1, 2) for t in (q, k, v))
            if caches[li] is not None:
                k = torch.cat([caches[li][0], k], 2); v = torch.cat([caches[li][1], v], 2)
            caches[li] = (k, v)
            a = F.scaled_dot_product_attention(q, k, v, is_causal=(caches[li][0].shape[2] == T_))
            x = x + b.proj(a.transpose(1, 2).reshape(B, T_, D))
            x = x + b.out(F.gelu(b.fc(b.ln2(x))))
        logits = m.head(m.ln(x))[:, -1] / temperature
        if top_k:
            vv, _ = torch.topk(logits, top_k)
            logits[logits < vv[:, [-1]]] = -float("inf")
        nxt = int(torch.multinomial(F.softmax(logits, -1), 1))
        pos0 += T
        if eot is not None and nxt == eot:
            break
        out.append(nxt)
        x_in = torch.tensor([[nxt]])
    return out


@torch.no_grad()
def generate_cached_batch(m, prompt_ids, k, n, temperature=1.0, top_k=50, eot=None):
    """k samples of the same prompt in one batch, with a KV cache; each list stops before its first eot."""
    c = m.c
    caches = [None] * len(m.blocks)
    x_in = torch.tensor([list(prompt_ids)] * k)
    pos0, out, done = 0, [[] for _ in range(k)], [False] * k
    for step in range(n):
        T = x_in.shape[1]
        if pos0 + T > c.ctx:
            break
        x = m.tok(x_in) + m.pos(torch.arange(pos0, pos0 + T))
        for li, b in enumerate(m.blocks):
            B, T_, D = x.shape
            q, kk, v = b.qkv(b.ln1(x)).split(D, dim=2)
            q, kk, v = (t.view(B, T_, b.heads, D // b.heads).transpose(1, 2) for t in (q, kk, v))
            if caches[li] is not None:
                kk = torch.cat([caches[li][0], kk], 2); v = torch.cat([caches[li][1], v], 2)
            caches[li] = (kk, v)
            a = F.scaled_dot_product_attention(q, kk, v, is_causal=(kk.shape[2] == T_))
            x = x + b.proj(a.transpose(1, 2).reshape(B, T_, D))
            x = x + b.out(F.gelu(b.fc(b.ln2(x))))
        logits = m.head(m.ln(x))[:, -1] / temperature
        if top_k:
            vv, _ = torch.topk(logits, top_k)
            logits[logits < vv[:, [-1]]] = -float("inf")
        nxt = torch.multinomial(F.softmax(logits, -1), 1)
        pos0 += T
        for j in range(k):
            t = int(nxt[j])
            if not done[j]:
                if eot is not None and t == eot:
                    done[j] = True
                else:
                    out[j].append(t)
        if all(done):
            break
        x_in = nxt
    return out
