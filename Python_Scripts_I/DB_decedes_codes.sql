    /**********************************************************************************************************************
    Propriétaire :	Guy Pépin
    Fréquence :		Bisannuelle
    Mandats :	    Octopus-23177
    Description :   Actionnaires décédés et leur bénéficiaires. Control pour viation.
    Notes :
    **********************************************************************************************************************/

    DECLARE @dateDebut AS VARCHAR(8)
    DECLARE @dateFin AS VARCHAR(8)

    SET @dateDebut = '20231201'
    SET @dateFin = '20240228'

    IF OBJECT_ID('tempdb..#LienParental') IS NOT NULL
    DROP TABLE #LienParental
    CREATE TABLE #LienParental (Id INT, Name NVARCHAR(30))

    INSERT INTO #LienParental
    VALUES (0 ,'Absent '),
           (1 ,'HeritiersLegaux '),
           (2 ,'Fils '),
           (3 ,'Fille '),
           (4 ,'Mere '),
           (5 ,'Soeur '),
           (6 ,'Frere '),
           (7 ,'Niece '),
           (8 ,'Neveux '),
           (9 ,'Tante '),
           (10 ,'Oncle '),
           (11 ,'GrandMere '),
           (12 ,'PetiteFille '),
           (13 ,'PetitFils '),
           (14 ,'Autre '),
           (15 ,'ConjointDeFait '),
           (16 ,'ConjointLegal '),
           (17 ,'GrandPere '),
           (18 ,'Pere ');

    IF OBJECT_ID('tempdb..#actionnaireDecede') IS NOT NULL
    DROP TABLE #actionnaireDecede

    SELECT V.ActionnaireId
         ,V.Prénom
         ,V.Nom
         ,CONVERT(VARCHAR(10), V.DateCreation, 120) AS DateCreation
         ,V.DateEffet
         ,V.DateNaissance
         ,V.DateDeces
         ,V.Motif
         ,V.AdhesionId
    INTO #actionnaireDecede
    FROM (
            SELECT rpl.Ad01_Personne AS ActionnaireId
                 ,p.Pe00_Prenom AS Prénom
                 ,p.Pe00_Nom AS Nom
                 ,r.Ad13_DateCreation AS DateCreation
                 ,r.Ad13_DateEffet AS DateEffet
                 ,p.Pe00_DtNaissance AS DateNaissance
                 ,pc.Pe05_Valeur AS DateDeces
                 ,rmc.Nom AS Motif
                 ,rpl.Ad01_Adhesion AS AdhesionId
            FROM Ad13_Rachat AS r
            JOIN Bof_BI.dbo.RefMotifCotisation AS rmc ON r.Ad13_MotifRachat = rmc.MotifCotisation
            JOIN Ad01_PersonnesLiees AS rpl ON r.Ad13_Adhesion = rpl.Ad01_Adhesion
                AND rpl.Ad01_Role = 1
            JOIN Pe00_Personnes AS p ON rpl.Ad01_Personne = p.Pe00_PersonnesId
            LEFT JOIN Pe05_Caracteristiques pc ON pc.Pe05_Personne = p.Pe00_PersonnesId
                AND pc.Pe05_Caracteristique = 4
                AND pc.Pe05_DtObsolete IS NULL
            WHERE Ad13_DateCreation BETWEEN @dateDebut AND @dateFin
              AND rmc.MotifCotisation IN (24, 105, 122, 146, 158, 9105, 9134, 9146, 9158) -- Decès ou annulation decès
              AND r.Ad13_Etat = 4

            UNION

            SELECT DISTINCT rpl.Ad01_Personne AS ActionnaireID
                 ,p.Pe00_Prenom AS Prénom
                 ,p.Pe00_Nom AS Nom
                 ,t.Lo05_Date AS DateCreation
                 ,ccot.Cp04_EffetDt AS DateEffet
                 ,p.Pe00_DtNaissance AS DateNaissance
                 ,pc.Pe05_Valeur AS DateDeces
                 ,'DecesRoulementAuConjointRachat' AS Motif
                 ,rpl.Ad01_Adhesion AS AdhesionId
            FROM Lo05_Transfert AS t
            JOIN Lo06_CotisationTransferee AS ct ON t.Lo05_TransfertId = ct.Lo06_TransfertId
            JOIN Cp04_Cotisation AS ccot ON ct.Lo06_CotisationDonneur = ccot.Cp04_CotisationId
            JOIN Ad01_PersonnesLiees AS rpl ON t.Lo05_AdhesionDonneur = rpl.Ad01_Adhesion
                AND rpl.Ad01_Role = 1
            JOIN Pe00_Personnes AS p ON rpl.Ad01_Personne = p.Pe00_PersonnesId
            LEFT JOIN Pe05_Caracteristiques pc ON pc.Pe05_Personne = p.Pe00_PersonnesId
                AND pc.Pe05_Caracteristique = 4 -- Décès
                AND pc.Pe05_DtObsolete IS NULL
            WHERE t.Lo05_Type = 3
              AND t.Lo05_Etat = 1
              AND t.Lo05_Date BETWEEN @dateDebut
                AND @dateFin
         ) AS V

    -- Date d'ouverture d'une adhesion, selon le mieux de nos connaissances
    DROP TABLE IF EXISTS #DateOuvertureAdhesion
    SELECT Ad08_Adhesion AS Adhesion
        ,MIN(Ad08_DtEntreeVigueur) AS DateOuvertureAdhesion
    INTO #DateOuvertureAdhesion
    FROM Ad08_Etat
    GROUP BY Ad08_Adhesion

    DROP TABLE IF EXISTS #AdhesionRachatDeces
    ELECT apl.Ad01_Adhesion
        ,rmc.Nom AS Motif
        ,SUM(coti.Cp04_MontantBrut) AS MontantRachat
    INTO #AdhesionRachatDeces
    FROM Cp04_Cotisation coti
    JOIN Cp00_Compte cmp ON cmp.Cp00_CompteId = coti.Cp04_Compte
    JOIN Ad01_PersonnesLiees apl ON apl.Ad01_Adhesion = cmp.Cp00_Adhesion
        AND apl.Ad01_Role = 1 -- Actionnaire
    JOIN Bof_BI.dbo.RefMotifCotisation AS rmc ON coti.Cp04_MotifCotisation = rmc.MotifCotisation
    WHERE Cp04_MotifCotisation in (24, 105, 122, 146, 158, 9105, 9134, 9146, 9158) -- Decès ou annulation decès
    GROUP BY apl.Ad01_Adhesion
        ,rmc.Nom

    DROP TABLE IF EXISTS #BaseRapport
    SELECT DISTINCT A.ActionnaireId
         , A.Prénom
         ,A.Nom
         ,A.DateCreation
         ,A.DateEffet
         ,A.DateNaissance
         ,A.DateDeces
         ,A.Motif
         ,A.AdhesionId
         ,ouvertAdh.DateOuvertureAdhesion
         ,ISNULL(BD.Ad05_Prenom + ' ' + BD.Ad05_Nom, '') AS Beneficiaire
         ,BD.Ad05_TauxPartage AS PourcentageDesignation
         ,ISNULL(p_liquid.Pe00_Prenom + p_liquid.Pe00_Nom, '') AS NomLiquidateur
         ,lp.Name AS LienParental
         ,ISNULL(BD.Ad05_Revocable, '') AS Revocabilite
         ,CASE
             WHEN AH.Ad00_Regime = 0
                 THEN 'Inconnu'
             WHEN AH.Ad00_Regime = 1
                 THEN 'REER'
             WHEN AH.Ad00_Regime = 2
                 THEN 'Hors-REER'
             WHEN AH.Ad00_Regime = 3
                 THEN 'REER-Conjoint'
             WHEN AH.Ad00_Regime = 4
                 THEN 'Autogere'
             WHEN AH.Ad00_Regime = 5
                 THEN 'Fantome'
        END AS TypeRegime
        ,ISNULL(rachat.MontantRachat, 0) AS MontantRachat
        ,ROW_NUMBER() OVER(PARTITION BY A.AdhesionId, A.Motif ORDER BY BD.Ad05_Prenom ASC) as rn
    INTO #BaseRapport
    FROM #actionnaireDecede A
    LEFT JOIN Ad05_Beneficiaire B ON B.Ad05_Adhesion = A.AdhesionId
        AND B.Ad05_DtObsolete IS NULL
    LEFT JOIN Ad05_BeneficiaireDetail BD ON BD.Ad05_Beneficiaire = B.Ad05_BeneficiaireId
    LEFT JOIN Ad00_Adhesion AH ON AH.Ad00_AdhesionId = A.AdhesionId
    JOIN #LienParental lp ON lp.Id = BD.Ad05_Lien
    LEFT JOIN Ad01_PersonnesLiees apl_liquid ON apl_liquid.Ad01_Adhesion = A.AdhesionId
        AND apl_liquid.Ad01_Role = 4 -- Liquidateur
    LEFT JOIN Pe00_Personnes p_liquid ON p_liquid.Pe00_PersonnesId = apl_liquid.Ad01_Personne
    JOIN #DateOuvertureAdhesion ouvertAdh ON ouvertAdh.Adhesion = A.AdhesionId
    LEFT JOIN #AdhesionRachatDeces rachat ON rachat.Ad01_Adhesion = A.AdhesionId
        AND rachat.Motif = A.Motif

    -- Rapport
    SELECT 'rapport_actionnaires_decede_avec_beneficiaire_controle_viaction_' + CONVERT(varchar,@dateDebut, 23) + '_'  + CONVERT(varchar,@dateFin, 23) AS NomRapport

    SELECT DISTINCT A.ActionnaireId
         , A.Prénom
         ,A.Nom
         ,A.DateCreation
         ,A.DateEffet
         ,A.DateNaissance
         ,A.DateDeces
         ,A.Motif
         ,A.AdhesionId
         ,A.DateOuvertureAdhesion
         ,A.Beneficiaire
         ,A.PourcentageDesignation
         ,A.NomLiquidateur
         ,A.LienParental
         ,A.Revocabilite
         ,A.TypeRegime
        ,CASE
            WHEN A.Motif = 'RachatApresDeces' AND A.rn = 1 THEN MontantRachat
            WHEN A.Motif = 'RachatApresDeces' AND A.rn > 1 THEN 0
            ELSE A.MontantRachat * A.PourcentageDesignation/100
        END AS MontantRachat
    FROM #BaseRapport A
    ORDER BY A.ActionnaireId, A.AdhesionId, A.Motif, A.Beneficiaire