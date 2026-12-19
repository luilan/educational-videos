p='interpretable_transformer.py'; s=open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep('''class Block(nn.Module):
    def __init__(self, d_model: int, n_heads: int, d_ff: int, use_ln: bool = False):
        super().__init__()
        # Hand-written weights need exact arithmetic, so LayerNorm is replaced by the identity.
        self.ln1 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.attn = CausalSelfAttention(d_model, n_heads)
        self.ln2 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.mlp = MLP(d_model, d_ff)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attn(self.ln1(x))
        x = x + self.mlp(self.ln2(x))
        return x''','''class Block(nn.Module):
    def __init__(self, d_model: int, n_heads: int, d_ff: int, use_ln: bool = False, attn: bool = True):
        super().__init__()
        # Hand-written weights need exact arithmetic, so LayerNorm is replaced by the identity.
        self.ln1 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.attn = CausalSelfAttention(d_model, n_heads) if attn else None
        self.ln2 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.mlp = MLP(d_model, d_ff)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.attn is not None:
            x = x + self.attn(self.ln1(x))
        x = x + self.mlp(self.ln2(x))
        return x''')
rep('''        n_layers: int = 2,
        d_ff: int = 24,''','''        n_layers: int = 2,
        d_ff: tuple = (2, 2),''')
rep('''        self.blocks = nn.ModuleList([Block(d_model, n_heads, d_ff) for _ in range(n_layers)])''','''        # layer 1: attention + MLP; layer 2: MLP only
        self.blocks = nn.ModuleList([Block(d_model, n_heads, d_ff[i], attn=(i == 0)) for i in range(n_layers)])''')
rep('''LOGIT = 17               # 17..26: one score per output digit 0..9''','''DIGIT = 17               # MLP 2 output: -10 * [v >= 10], so PAIR + CARRY + DIGIT = the answer digit''')
a=s.index("        # ---- layer 2 MLP")
b=s.index("\nmodel_shorthand_name = ")
s=s[:a]+'''        # ---- layer 2 MLP: v = a_c + b_c + carry (0..19); digit = v - 10 * [v >= 10], one steep step
        m2 = model.blocks[1].mlp
        for j, bias in ((0, -9.0), (1, -10.0)):  # ReLU(v - 9) - ReLU(v - 10) = [v >= 10] at integers
            m2.fc1.weight[j, PAIR] = 1.0
            m2.fc1.weight[j, CARRY] = 1.0
            m2.fc1.bias[j] = bias
        m2.fc2.weight[DIGIT, 0] = -10.0
        m2.fc2.weight[DIGIT, 1] = 10.0
        # ---- unembedding: with u = PAIR + CARRY + DIGIT (the answer digit), score_d = 2 d u - d^2 = u^2 - (u - d)^2,
        #      largest for d = u. The constant -d^2 comes from the one-hot QC, which sums to 1 at answer positions.
        for d in range(10):
            row = model.head.weight[st[str(d)]]
            for dim in (PAIR, CARRY, DIGIT):
                row[dim] = 2.0 * d
            for c in range(6):
                row[QC + c] = -float(d * d)

'''+s[b:]
rep('model_shorthand_name = "PlaceValueCarryExact"','model_shorthand_name = "QuadraticReadout"')
rep('''model_description = ("Attempt 1 without the +M-M score cancellation (float32 precision). Head 0 sums''','''model_description = ("Mod 10 as one step (2 ReLUs), digit read out with scores 2du - d^2, no attention in layer 2. Head 0 sums''')
open(p,'w').write(s)
