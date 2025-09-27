# Ruby Script that reads a file and returns the following information:

require 'json'

def analyze_file(file_path)
  content = File.read(file_path)

  # Getting the total characters in the content
  total_chars = content.length
  # Splitting the content by spaces to get the total words
  total_words = content.split.length
  # Splitting the content by lines to get the total lines
  total_lines = content.lines.count
  # Grouping the characters by themselves and getting the most frequent one
  freq_char = content.each_char.group_by(&:itself).values.max_by(&:size).first
  # Splitting the content by spaces and getting the most frequent word
  freq_word = content.split.group_by(&:itself).values.max_by(&:size).first

  {
    "file_path" => file_path,
    "total_characters" => total_chars,
    "total_words" => total_words,
    "total_lines" => total_lines,
    "most_frequent_character" => freq_char,
    "most_frequent_word" => freq_word
  }
end

# if ARGV.length != 1
#   puts "Usage: #{__FILE__} <file_path>"
#   exit 1
# end

result = analyze_file($stdin.read.strip)
puts JSON.pretty_generate(result)




