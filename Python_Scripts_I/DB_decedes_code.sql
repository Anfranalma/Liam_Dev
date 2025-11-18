/**********************************************************************************************************************
Propriétaire :	Véronique Maltaise
Fréquence :		Annuelle
Mandats :	    Octopus-6782
Description :   Liste des rachats décès pour le control Viaction
Notes :          
**********************************************************************************************************************/
DECLARE @dateDebut AS VARCHAR(8)
DECLARE @dateFin AS VARCHAR(8)

SET @dateDebut = '20190601'
SET @dateFin = '20191130'

SELECT	V.ActionnaireId, V.Prénom, V.Nom , CONVERT(VARCHAR(10), V.DateCreation, 120) AS DateCreation, V.DateEffet, V.Motif
FROM (
	SELECT	rpl.Ad01_Personne AS ActionnaireId, p.Pe00_Prenom AS Prénom, p.Pe00_Nom AS Nom, r.Ad13_DateCreation AS DateCreation, r.Ad13_DateEffet AS DateEffet, rmc.Nom AS Motif
	FROM	Ad13_Rachat AS r
	JOIN	Bof_BI.dbo.RefMotifCotisation AS rmc	ON	r.Ad13_MotifRachat = rmc.MotifCotisation
	JOIN	Ad01_PersonnesLiees AS rpl				ON	r.Ad13_Adhesion = rpl.Ad01_Adhesion
														AND rpl.Ad01_Role = 1
	JOIN	Pe00_Personnes AS p						ON	rpl.Ad01_Personne = p.Pe00_PersonnesId
	WHERE	Ad13_DateCreation BETWEEN @dateDebut AND @dateFin
			AND Nom LIKE '%deces%'
			AND r.Ad13_Etat = 4

	UNION 

	SELECT	DISTINCT rpl.Ad01_Personne AS ActionnaireID, p.Pe00_Prenom AS Prénom, p.Pe00_Nom AS Nom, 
			t.Lo05_Date AS DateCreation, ccot.Cp04_EffetDt AS DateEffet, 'DecesRoulementAuConjointRachat' AS Motif
	FROM	Lo05_Transfert AS t
	JOIN	Lo06_CotisationTransferee AS ct			ON	t.Lo05_TransfertId = ct.Lo06_TransfertId
	JOIN	Cp04_Cotisation AS ccot					ON	ct.Lo06_CotisationDonneur = ccot.Cp04_CotisationId
	JOIN	Ad01_PersonnesLiees AS rpl				ON	t.Lo05_AdhesionDonneur = rpl.Ad01_Adhesion
														AND rpl.Ad01_Role = 1
	JOIN	Pe00_Personnes AS p						ON	rpl.Ad01_Personne = p.Pe00_PersonnesId
	WHERE	t.Lo05_Type = 3
			AND t.Lo05_Etat = 1
			AND t.Lo05_Date BETWEEN @dateDebut AND @dateFin
) AS V