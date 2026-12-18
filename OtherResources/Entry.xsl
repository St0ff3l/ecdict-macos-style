<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
<xsl:output method="xml" omit-xml-declaration="yes"/>
<xsl:template match="@*|node()">
 <xsl:copy><xsl:apply-templates select="@*|node()"/></xsl:copy>
</xsl:template>
<xsl:template match="*[local-name()='div' and ../*[local-name()='h1']]">
 <xsl:for-each select="text()[normalize-space()]">
  <xsl:variable name="s" select="normalize-space(.)"/>
  <xsl:variable name="p" select="substring-before($s,' ')"/>
  <xsl:choose>
   <xsl:when test="position()=1 and starts-with($s,'*[') and contains($s,']')">
    <span class="ipa"> | <xsl:value-of select="substring-before(substring-after($s,'*['),']')"/> | </span>
    <xsl:variable name="tail" select="normalize-space(substring-after($s,']'))"/>
    <xsl:if test="$tail!=''"><span class="meta"><xsl:value-of select="$tail"/></span></xsl:if>
   </xsl:when>
   <xsl:when test="position()=last() and position()>1 and starts-with($s,'(') and substring($s,string-length($s))=')' and contains($s,'/') and translate($s,'0123456789-/() 高研四六托雅初专八宝GRE','')=''">
    <div class="rank"><xsl:value-of select="$s"/></div>
   </xsl:when>
   <xsl:otherwise>
    <xsl:variable name="pos"><xsl:choose>
     <xsl:when test="$p='n.'">noun</xsl:when>
     <xsl:when test="$p='a.' or $p='adj.'">adjective</xsl:when>
     <xsl:when test="$p='adv.' or $p='ad.'">adverb</xsl:when>
     <xsl:when test="$p='v.'">verb</xsl:when>
     <xsl:when test="$p='vt.'">transitive verb</xsl:when>
     <xsl:when test="$p='vi.'">intransitive verb</xsl:when>
     <xsl:when test="$p='prep.'">preposition</xsl:when>
     <xsl:when test="$p='pron.'">pronoun</xsl:when>
     <xsl:when test="$p='conj.'">conjunction</xsl:when>
    </xsl:choose></xsl:variable>
    <xsl:choose>
     <xsl:when test="string($pos)!=''"><span class="pos"><xsl:value-of select="$pos"/></span><div class="sense"><xsl:value-of select="substring-after($s,' ')"/></div></xsl:when>
     <xsl:when test="starts-with($s,'[') and contains($s,']')"><div class="sense"><span class="domain"><xsl:value-of select="substring-before($s,']')"/>] </span><xsl:value-of select="substring-after($s,']')"/></div></xsl:when>
     <xsl:otherwise><div class="sense"><xsl:value-of select="."/></div></xsl:otherwise>
    </xsl:choose>
   </xsl:otherwise>
  </xsl:choose>
 </xsl:for-each>
</xsl:template>
</xsl:stylesheet>
