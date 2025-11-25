from bflex import *
from bftape import bftape
import bfio

class bfexcu():
    def __init__(self, lexer: bflex):
        self.memory = bftape()
        self.lexer = lexer
    
    def run_brainfuck(self):
        tok = self.lexer.next()
        while tok != None:
            match tok:
                case Token.PLUS:
                    self.memory.inc_val()
                case Token.MINUS:
                    self.memory.dec_val()
                case Token.SHIFTL:
                    self.memory.dec_pos()
                case Token.SHIFTR:
                    self.memory.inc_pos()            
                case Token.SQUAREBL:
                    if self.memory.read_val() == 0:
                        depth = 1
                        while depth > 0:
                            tok = self.lexer.next()
                            if tok == None:
                                raise Exception("Unmatched [")
                            if tok == Token.SQUAREBL:
                                depth += 1
                            elif tok == Token.SQUAREBR:
                                depth -= 1
                case Token.SQUAREBR:
                    if self.memory.read_val() != 0:
                        current_line, current_pos = self.lexer.getlinepos()
                        depth = 1
                        
                        if current_pos > 0:
                            self.lexer.jumpto(current_line, current_pos - 1)
                        elif current_line > 0:
                            self.lexer.jumpto(current_line - 1, len(self.lexer.lines[current_line - 1]) - 1)
                        else:
                            raise Exception("Unmatched ]")
                        
                        while depth > 0:
                            line, pos = self.lexer.getlinepos()
                            
                            if pos > 0:
                                pos -= 1
                            elif line > 0:
                                line -= 1
                                pos = len(self.lexer.lines[line]) - 1
                            else:
                                raise Exception("Unmatched ]")
                            
                            self.lexer.jumpto(line, pos)
                            char = self.lexer.lines[line][pos]
                            
                            if not char.isspace():
                                tok_check = bflex.translate(char)
                                if tok_check == Token.SQUAREBR:
                                    depth += 1
                                elif tok_check == Token.SQUAREBL:
                                    depth -= 1
                        
                        line, pos = self.lexer.getlinepos()
                        if pos > 0:
                            self.lexer.jumpto(line, pos - 1)
                        elif line > 0:
                            self.lexer.jumpto(line - 1, len(self.lexer.lines[line - 1]) - 1)
                            
                case Token.INPUT:
                    c = bfio.getchar()
                    self.memory.write_val(c)
                case Token.OUTPUT:
                    c = self.memory.read_val()
                    bfio.putchar(c)
            tok = self.lexer.next()