SELECT COUNT(*) AS 'number_players'
FROM players
WHERE (bats = 'R' AND throws = 'L')
OR (bats = 'L' AND throws = 'R') ;


