# Two-site construction notes

We searched for a lower bound $x$ using vertical pairs of sites on the
matching lattice, with open probability $p=1-x$. We also screened connected
three-site blocks with restricted contacts at $x=0.556789$ and $0.55856$.
At each target, 648 choices passed the root test but none passed the first
domination test. This rules out only the choices screened.

For the two-site blocks, symmetry reduces each message cone to two rays.
With upper sent ratio $b=1/x$, closure requires $g_x(a)\le0$ and domination
requires $L_x(a)\ge0$ at the lower ray $a$. Comparing the zero of the
affine slack $L_x$ with the root of the cubic $g_x$ lets us search by
rational mediants without rounding either root. With a nine-digit denominator
limit we obtained $x=302622287/543514296$. Rounding the lower ray down to a
multiple of $10^{-24}$ leaves both inequalities strict.

The sent and received cones contain the initial messages and remain closed
under every update, so they cover explorations of arbitrary depth. At both
received endpoints we checked all 18 nontrivial increasing events for the
three children using exact fractions. By mixing, the contact indicators
dominate three independent Bernoulli-$x$ variables throughout the cone.
If $p_c(S)<x$, the coupled exploration would therefore percolate on the
matching lattice at $1-x$, contradicting $p_c(S)+p_c(S^*)\ge1$.
