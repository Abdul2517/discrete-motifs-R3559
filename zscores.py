"""T6 (Member 3): Z-scores against the degree-preserving null model."""
from statistics import mean, pstdev
from randomize import randomize
from triad import triad_census


def null_counts(nodes, edges, num_random, attempts, base_seed):
    """Census of each random network. Random graph i uses seed base_seed + i and starts from G."""
    return [triad_census(nodes, randomize(edges, attempts, base_seed + i))
            for i in range(num_random)]


def z_scores(real_counts, random_counts):
    """Z_k = (N_k(G) - mu_k) / sigma_k with population std; Z = 0 if sigma = 0."""
    mus, sigmas, zs = [], [], []
    for k in range(13):
        vals = [rc[k] for rc in random_counts]
        mu, sd = mean(vals), pstdev(vals)
        mus.append(mu); sigmas.append(sd)
        zs.append(0.0 if sd == 0 else (real_counts[k] - mu) / sd)
    return mus, sigmas, zs


def label(z):
    return "MOTIF" if z > 2 else "anti-motif" if z < -2 else "-"
