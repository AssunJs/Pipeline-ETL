-- ==========================================
-- 1. CHIFFRE D'AFFAIRES TOTAL
-- ==========================================

SELECT
    ROUND(
        SUM(v.quantite * p.prix),
        2
    ) AS chiffre_affaires_total
FROM vente v
JOIN produit p
    ON v.id_produit = p.id_produit;


-- ==========================================
-- 2. VENTES PAR PRODUIT
-- ==========================================

SELECT
    p.id_produit,
    p.nom,
    SUM(v.quantite) AS quantite_vendue,
    ROUND(
        SUM(v.quantite * p.prix),
        2
    ) AS chiffre_affaires
FROM vente v
JOIN produit p
    ON v.id_produit = p.id_produit
GROUP BY
    p.id_produit,
    p.nom
ORDER BY
    chiffre_affaires DESC;


-- ==========================================
-- 3. VENTES PAR VILLE
-- ==========================================

SELECT
    m.ville,
    SUM(v.quantite) AS quantite_vendue,
    ROUND(
        SUM(v.quantite * p.prix),
        2
    ) AS chiffre_affaires
FROM vente v
JOIN produit p
    ON v.id_produit = p.id_produit
JOIN magasin m
    ON v.id_magasin = m.id_magasin
GROUP BY
    m.ville
ORDER BY
    chiffre_affaires DESC;


-- ==========================================
-- 4. RESULTATS STOCKES
-- ==========================================

SELECT
    id_analyse,
    type_analyse,
    date_analyse,
    resultat
FROM analyse
ORDER BY date_analyse;

