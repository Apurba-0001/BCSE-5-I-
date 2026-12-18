;; This is a comment. The extension will color it differently!

;; 1. Printing text
(format t "--- Lisp Test Script ---~%")
(format t "Hello! Your CLISP environment is working perfectly.~%~%")

;; 2. Setting a variable
(defparameter *my-number* 10)

;; 3. Creating a custom function
(defun check-number (n)
  (if (> n 5)
      (format t "~A is greater than 5!~%" n)
      (format t "~A is 5 or less.~%" n)))

;; 4. Running the function using our variable
(check-number *my-number*)