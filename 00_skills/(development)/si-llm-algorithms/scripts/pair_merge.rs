fn most_frequent_pair(tokens: &[String]) -> Option<(String, String)> {
    let mut counts: Vec<((String, String), usize)> = Vec::new();
    for window in tokens.windows(2) {
        let pair = (window[0].clone(), window[1].clone());
        if let Some(found) = counts.iter_mut().find(|(item, _)| *item == pair) {
            found.1 += 1;
        } else {
            counts.push((pair, 1));
        }
    }
    counts
        .into_iter()
        .max_by(|left, right| left.1.cmp(&right.1).then_with(|| right.0.cmp(&left.0)))
        .map(|(pair, _)| pair)
}

fn merge_pair(tokens: &[String], pair: &(String, String)) -> Vec<String> {
    let mut merged = Vec::new();
    let mut index = 0;
    while index < tokens.len() {
        if index + 1 < tokens.len() && tokens[index] == pair.0 && tokens[index + 1] == pair.1 {
            merged.push(format!("{}{}", pair.0, pair.1));
            index += 2;
        } else {
            merged.push(tokens[index].clone());
            index += 1;
        }
    }
    merged
}

#[cfg(test)]
mod tests {
    use super::{merge_pair, most_frequent_pair};

    #[test]
    fn pair_is_stable() {
        let tokens: Vec<String> = ["a", "b", "a", "b"].iter().map(|item| (*item).to_string()).collect();
        let pair = most_frequent_pair(&tokens).expect("pair");
        assert_eq!(pair, ("a".to_string(), "b".to_string()));
        assert_eq!(
            merge_pair(&tokens, &pair),
            vec!["ab".to_string(), "ab".to_string()]
        );
    }

    #[test]
    fn one_token_has_no_pair() {
        let tokens = vec!["solo".to_string()];
        assert_eq!(most_frequent_pair(&tokens), None);
    }
}
